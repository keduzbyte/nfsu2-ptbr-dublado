#!/usr/bin/env python3
"""Binary patch for DXVK inside libnfsu2_android.so to work around the PowerVR
B-Series (BXM-8-256, MT6855) Vulkan driver crash in vkCreateGraphicsPipelines
when a subpass has trailing VK_ATTACHMENT_UNUSED color references.

Upstream reference (PowerVR driver 1.15@6133110, item #3):
  SIGSEGV in vkCreateGraphicsPipelines with a trailing VK_ATTACHMENT_UNUSED
  colour reference. Workaround: drop trailing unused colour references from
  both the subpass and the pipeline (shorter-array padding rule).

DXVK (1.9.x / 1.10.x) always emits MaxNumRenderTargets (8) color references
from DxvkRenderPass::createRenderPass() and sets
VkPipelineColorBlendStateCreateInfo::attachmentCount = 8 in
DxvkGraphicsPipeline::createPipeline(). This patch computes the number of
active color attachments (index after last non-UNDEFINED format) and stores
it in both places.

Patched sites (virtual address == file offset for the RX segment):
  * 0x576d3c  DxvkRenderPass::createRenderPass:        mov w8,#8   -> bl cave_a
  * 0x55daa8  DxvkGraphicsPipeline::createPipeline:    mov w9,#8   -> bl cave_b
Caves (zero padding inside .text, unreferenced):
  * cave_a @ 0x842310c
  * cave_b @ 0x842314c
"""
import sys
from keystone import Ks, KS_ARCH_ARM64, KS_MODE_LITTLE_ENDIAN

ADDR_CREATE_RENDER_PASS_PATCH = 0x576D3C
ADDR_CREATE_PIPELINE_PATCH = 0x55DAA8
CAVE_A = 0x842310C
CAVE_B = 0x842314C

ORIG_RP = bytes.fromhex("08018052")  # mov w8, #8 (movz w8, #8)
ORIG_PL = bytes.fromhex("09018052")  # mov w9, #8 (movz w9, #8)

ASM_A = """
    add x10, x13, #0x14
    mov w8, wzr
    mov w9, #0
loop_a:
    ldr w11, [x10]
    cbz w11, skip_a
    add w8, w9, #1
skip_a:
    add x10, x10, #8
    add w9, w9, #1
    cmp w9, #8
    b.lo loop_a
    ret
"""

# NOTE: do NOT touch w11 here: it is live at the patch site (holds the
# 0xaaaaaaab magic multiplier used at 0x55dae8 to compute stageCount).
ASM_B = """
    ldr x10, [sp, #0x10]
    add x10, x10, #0x14
    mov w9, wzr
    mov w12, #0
loop_b:
    ldr w13, [x10]
    cbz w13, skip_b
    add w9, w12, #1
skip_b:
    add x10, x10, #8
    add w12, w12, #1
    cmp w12, #8
    b.lo loop_b
    ret
"""


def assemble(asm: str, addr: int) -> bytes:
    ks = Ks(KS_ARCH_ARM64, KS_MODE_LITTLE_ENDIAN)
    enc, _ = ks.asm(asm, addr)
    return bytes(enc)


def bl(from_addr: int, to_addr: int) -> bytes:
    delta = (to_addr - from_addr) >> 2
    if not (-(1 << 25) <= delta < (1 << 25)):
        raise ValueError("bl out of range")
    imm = delta & 0x3FFFFFF
    return (0x94000000 | imm).to_bytes(4, "little")


def main():
    src, dst = sys.argv[1], sys.argv[2]
    data = bytearray(open(src, "rb").read())

    code_a = assemble(ASM_A, CAVE_A)
    code_b = assemble(ASM_B, CAVE_B)
    print(f"cave_a: {len(code_a)} bytes @ {CAVE_A:#x}")
    print(f"cave_b: {len(code_b)} bytes @ {CAVE_B:#x}")

    # sanity: caves must be all-zero padding
    for caddr, clen, name in ((CAVE_A, len(code_a), "cave_a"), (CAVE_B, len(code_b), "cave_b")):
        if any(data[caddr:caddr + clen]):
            raise SystemExit(f"{name} not empty")
    if CAVE_A + len(code_a) > CAVE_B:
        raise SystemExit("caves overlap")

    # sanity: original instructions
    if bytes(data[ADDR_CREATE_RENDER_PASS_PATCH:ADDR_CREATE_RENDER_PASS_PATCH + 4]) != ORIG_RP:
        raise SystemExit("unexpected bytes at createRenderPass patch site")
    if bytes(data[ADDR_CREATE_PIPELINE_PATCH:ADDR_CREATE_PIPELINE_PATCH + 4]) != ORIG_PL:
        raise SystemExit("unexpected bytes at createPipeline patch site")

    # write caves
    data[CAVE_A:CAVE_A + len(code_a)] = code_a
    data[CAVE_B:CAVE_B + len(code_b)] = code_b

    # write branches
    data[ADDR_CREATE_RENDER_PASS_PATCH:ADDR_CREATE_RENDER_PASS_PATCH + 4] = bl(ADDR_CREATE_RENDER_PASS_PATCH, CAVE_A)
    data[ADDR_CREATE_PIPELINE_PATCH:ADDR_CREATE_PIPELINE_PATCH + 4] = bl(ADDR_CREATE_PIPELINE_PATCH, CAVE_B)

    open(dst, "wb").write(data)

    # verify disassembly
    from capstone import Cs, CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN
    md = Cs(CS_ARCH_ARM64, CS_MODE_LITTLE_ENDIAN)
    print("\n-- verification --")
    for addr, n, label in (
        (ADDR_CREATE_RENDER_PASS_PATCH, 2, "createRenderPass patch"),
        (ADDR_CREATE_PIPELINE_PATCH, 2, "createPipeline patch"),
        (CAVE_A, len(code_a) // 4, "cave_a"),
        (CAVE_B, len(code_b) // 4, "cave_b"),
    ):
        print(f"[{label}]")
        for i in md.disasm(bytes(data[addr:addr + n * 4]), addr):
            print(f"  {i.address:08x}: {i.bytes.hex():8s} {i.mnemonic:8s} {i.op_str}")


if __name__ == "__main__":
    main()
