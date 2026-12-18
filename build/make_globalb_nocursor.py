#!/usr/bin/env python3
"""Zera a textura PC_CURSOR (32x32 DXT3) dentro de GLOBALB.BUN e GlobalB.lzc.

O cursor de seta do frontend e carregado do TPK dentro do GLOBALB (GlobalB.lzc /
GLOBALB.BUN). Zeramos os bytes da textura PC_CURSOR para o cursor nunca aparecer.
Gera GLOBALB.BUN sem cursor e recompacta GlobalB.lzc em JDLZ (sem matches
sobrepostos, que o decoder do jogo nao aceita).
"""
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_frontb_nocursor_nooverlap as jdlz

CURSOR_OFF = 0x169F00
CURSOR_SIZE = 1344


def patch(buf: bytes) -> bytes:
    raw = bytearray(buf)
    before = raw[CURSOR_OFF:CURSOR_OFF + 16]
    print("PC_CURSOR before:", before.hex())
    if before[:8] != bytes(8):
        raise SystemExit("unexpected PC_CURSOR header bytes")
    for p in range(CURSOR_OFF, CURSOR_OFF + CURSOR_SIZE):
        raw[p] = 0
    print("PC_CURSOR after :", raw[CURSOR_OFF:CURSOR_OFF + 16].hex())
    return bytes(raw)


def main():
    bun_in, bun_out, lzc_in, lzc_out = [Path(x) for x in sys.argv[1:5]]
    bun = bun_in.read_bytes()
    lzc = lzc_in.read_bytes()
    dec = jdlz.jdlz_decompress(lzc)
    if dec != bun:
        raise SystemExit("GlobalB.lzc does not decompress to GLOBALB.BUN")
    patched = patch(bun)
    bun_out.write_bytes(patched)
    comp = jdlz.jdlz_compress(patched)
    check = jdlz.jdlz_decompress(comp)
    if check != patched:
        for p in range(len(patched)):
            if check[p] != patched[p]:
                raise SystemExit(f"roundtrip mismatch at {p:#x}")
    lzc_out.write_bytes(comp)
    print(f"written {bun_out} ({len(patched)} bytes) and {lzc_out} ({len(comp)} bytes)")


if __name__ == "__main__":
    main()
