#!/usr/bin/env python3
"""Gera uma FrontB.lzc (JDLZ) com a textura PC_CURSOR 100% transparente.

A FrontB.lzc original (US) e um bloco JDLZ que descompacta para o pacote
FRONTEND (5.969.488 bytes). Dentro dele existe o TPK "Global\\FrontEndTexturesPC.tpk"
com a textura PC_CURSOR (32x32 DXT3, 3 niveis de mip). Zeramos os bytes dessa
textura (alpha 0 em todos os texels) e recompactamos o pacote em JDLZ, de modo
que o cursor de seta do jogo nunca apareca na tela.
"""
import struct
import sys
from pathlib import Path

HEADER = 16


def jdlz_decompress(src: bytes) -> bytes:
    assert src[:4] == b"JDLZ", "not JDLZ"
    size = struct.unpack_from("<I", src, 8)[0]
    out = bytearray()
    i = HEADER
    f1 = 1
    f2 = 1
    while len(out) < size:
        if f1 == 1:
            f1 = src[i] | 0x100
            i += 1
        if f2 == 1:
            f2 = src[i] | 0x100
            i += 1
        if f1 & 1:
            b0, b1 = src[i], src[i + 1]
            i += 2
            if f2 & 1:
                dist = (b0 & 0x0F) + 1
                length = (b1 | ((b0 & 0xF0) << 4)) + 3
            else:
                dist = (b1 | ((b0 & 0xE0) << 3)) + 17
                length = (b0 & 0x1F) + 3
            f2 >>= 1
            if dist > len(out):
                raise ValueError("bad back-reference")
            for _ in range(length):
                if len(out) >= size:
                    break
                out.append(out[-dist])
        else:
            out.append(src[i])
            i += 1
        f1 >>= 1
    if len(out) != size:
        raise ValueError("size mismatch")
    return bytes(out)


def jdlz_compress(data: bytes) -> bytes:
    """Compressor LZ77 guloso compativel com JDLZ (near e far)."""
    n = len(data)
    HASH_BITS = 15
    HASH_MASK = (1 << HASH_BITS) - 1
    heads = [-1] * (1 << HASH_BITS)
    prev = [-1] * n

    # 1) Encontra simbolos (literais e back-references)
    syms = []
    i = 0
    while i < n:
        best_len = 0
        best_dist = 0
        if i + 3 <= n:
            h = ((data[i] << 10) ^ (data[i + 1] << 5) ^ data[i + 2]) & HASH_MASK
            cand = heads[h]
            chain = 0
            while cand >= 0 and chain < 64:
                dist = i - cand
                if dist > 2064:
                    break
                max_len = 4098 if dist <= 16 else 34
                lim = min(max_len, n - i, dist)
                if lim > best_len and data[cand] == data[i]:
                    l = 0
                    while l < lim and data[cand + l] == data[i + l]:
                        l += 1
                    if l > best_len:
                        best_len = l
                        best_dist = dist
                        if l >= 256:
                            break
                cand = prev[cand]
                chain += 1
        if best_len >= 3:
            syms.append((1, best_dist <= 16, best_dist, best_len))
            end = i + best_len
            for j in range(i, min(end, n - 2)):
                h = ((data[j] << 10) ^ (data[j + 1] << 5) ^ data[j + 2]) & HASH_MASK
                prev[j] = heads[h]
                heads[h] = j
            i = end
        else:
            syms.append((0, data[i]))
            if i + 3 <= n:
                h = ((data[i] << 10) ^ (data[i + 1] << 5) ^ data[i + 2]) & HASH_MASK
                prev[i] = heads[h]
                heads[h] = i
            i += 1

    # 2) Serializa imitando exatamente o decoder JDLZ
    out = bytearray(b"JDLZ" + bytes((0x02, 0x10, 0x00, 0x00)))
    out += struct.pack("<II", n, 0)
    assert len(out) == HEADER
    f1_pos = len(out)
    out.append(0)
    f1_val = 0
    f2_pos = len(out)
    out.append(0)
    f2_val = 0
    sym_in_group = 0
    ref_in_group = 0

    for s in syms:
        # Topo do loop do decoder: recarrega F1/F2 quando o byte anterior esgotou.
        if sym_in_group == 8:
            out[f1_pos] = f1_val
            f1_pos = len(out)
            out.append(0)
            f1_val = 0
            sym_in_group = 0
        if ref_in_group == 8:
            out[f2_pos] = f2_val
            f2_pos = len(out)
            out.append(0)
            f2_val = 0
            ref_in_group = 0
        if s[0] == 0:
            out.append(s[1])
            sym_in_group += 1
        else:
            _, near, dist, length = s
            f1_val |= 1 << sym_in_group
            if near:
                f2_val |= 1 << ref_in_group
                v = length - 3
                b0 = ((dist - 1) & 0x0F) | (((v >> 8) & 0x0F) << 4)
                b1 = v & 0xFF
            else:
                v = dist - 17
                b0 = (((v >> 8) & 0x07) << 5) | ((length - 3) & 0x1F)
                b1 = v & 0xFF
            out.append(b0)
            out.append(b1)
            sym_in_group += 1
            ref_in_group += 1

    out[f1_pos] = f1_val
    out[f2_pos] = f2_val
    struct.pack_into("<I", out, 12, len(out))
    return bytes(out)


def main():
    src_lzc = Path(sys.argv[1])
    out_lzc = Path(sys.argv[2])
    dec_path = Path(sys.argv[3]) if len(sys.argv) > 3 else None
    blob = jdlz_decompress(src_lzc.read_bytes())
    if dec_path and dec_path.exists():
        blob = dec_path.read_bytes()
    raw = bytearray(blob)

    tpk_off = blob.find(b"Global\\FrontEndTexturesPC.tpk")
    if tpk_off < 0:
        raise SystemExit("TPK path not found")
    tpk_base = blob.rfind(b"\x00\x00\x30\xb3", 0, tpk_off)
    if tpk_base < 0:
        raise SystemExit("TPK header not found")
    ent_hdr = blob.find(struct.pack("<I", 0x33310004), tpk_base, tpk_base + 0x40000)
    ent_size = struct.unpack_from("<I", blob, ent_hdr + 4)[0]
    n_ent = ent_size // 0x7C
    cursor = None
    for k in range(n_ent):
        e = ent_hdr + 8 + k * 0x7C
        name = blob[e + 0x0C:e + 0x24].split(b"\0")[0].decode("latin1")
        if name == "PC_CURSOR":
            dataoff, paloff, datasz, palsz, lvl0 = struct.unpack_from("<5I", blob, e + 0x30)
            cursor = (dataoff, datasz)
            break
    if cursor is None:
        raise SystemExit("PC_CURSOR entry not found")
    dataoff, datasz = cursor
    data_hdr = blob.find(struct.pack("<I", 0x33320002), ent_hdr, tpk_base + 0x40000)
    data_content = data_hdr + 8
    data_base = (data_content + 127) & ~127
    cur_off = data_base + dataoff
    print(f"TPK @ {tpk_base:#x} entries @ {ent_hdr:#x} data @ {data_base:#x} PC_CURSOR @ {cur_off:#x} size {datasz}")
    print("PC_CURSOR before:", raw[cur_off:cur_off + 16].hex())
    for p in range(cur_off, cur_off + datasz):
        raw[p] = 0
    print("PC_CURSOR after :", raw[cur_off:cur_off + 16].hex())

    comp = jdlz_compress(bytes(raw))
    check = jdlz_decompress(comp)
    if check != bytes(raw):
        for p in range(len(raw)):
            if check[p] != raw[p]:
                raise SystemExit(f"roundtrip mismatch at {p:#x}")
    if bytes(raw) == blob:
        raise SystemExit("nothing changed")
    out_lzc.write_bytes(comp)
    print(f"written {out_lzc} ({len(comp)} bytes; original {src_lzc.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
