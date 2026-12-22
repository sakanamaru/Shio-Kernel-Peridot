"""Check the raw arm64 entry and the pinned SukiSU Android KP 0.14 payload."""

import argparse
import struct
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def entry(image):
    check(image[56:60] == b"ARM\x64", "missing arm64 Image magic")
    # EFI-compatible GKI starts with MZ followed by an AArch64 B instruction.
    offset = 4 if image[:2] == b"MZ" else 0
    word = struct.unpack_from("<I", image, offset)[0]
    check(word >> 26 == 0b000101, "unexpected arm64 entry instruction")
    delta = word & 0x3FFFFFF
    if delta & (1 << 25):
        delta -= 1 << 26
    target = offset + delta * 4
    check(64 <= target <= len(image) - 4, f"branch outside Image at {target:#x}")
    return target


def verify(base, payload, patched):
    entry(base)
    target = entry(patched)
    check(len(payload) == 294384, "unexpected kpimg length")
    check(payload[:12] == b"KP1158\0\0\0\0\x0e\0", "unexpected KP header/version")
    start = (len(base) + 4095) & ~4095
    check(target == start + 4096, "branch misses KP setup code")
    embedded = patched[start:start + len(payload)]
    # kptools fills per-kernel preset fields in the first page.
    check(embedded[:64] == payload[:64], "KP metadata mismatch")
    check(embedded[4096:] == payload[4096:], "incomplete or modified KP code")
    check(patched[8:16] == base[8:16], "arm64 text offset changed")
    check(patched[64:len(base)] == base[64:], "kernel body differs from bridge Image")
    size = struct.unpack_from("<Q", patched, 16)[0]
    original = struct.unpack_from("<Q", base, 16)[0]
    check(size >= max(original, len(patched)) + len(payload),
          "insufficient arm64 memory reservation for relocated KP")
    print(f"Verified arm64 branch {target:#x}, KP bytes {len(payload)}, image_size {size:#x}")


def preserve_pac(base, patched):
    """Restore PACIASP/PACIBSP hints removed by the pinned tool, fail on other edits."""
    check(len(patched) > len(base), "missing appended payload")
    result = bytearray(patched)
    restored = 0
    for offset in range(64, len(base), 4096):
        end = min(offset + 4096, len(base))
        if base[offset:end] == patched[offset:end]:
            continue
        for pos in range(offset, end, 4):
            original = base[pos:pos + 4]
            current = patched[pos:pos + 4]
            if original == current:
                continue
            check(original in (bytes.fromhex("3f2303d5"), bytes.fromhex("7f2303d5"))
                  and current == bytes.fromhex("1f2003d5"),
                  f"unexpected kernel modification at {pos:#x}")
            result[pos:pos + 4] = original
            restored += 1
    print(f"Restored {restored} original PAC entry instructions")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preserve-pac", type=Path, metavar="OUTPUT",
                        help="write verified Image with original PAC instructions")
    for name in ("base", "payload", "patched"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    try:
        base = args.base.read_bytes()
        patched = args.patched.read_bytes()
        if args.preserve_pac:
            patched = preserve_pac(base, patched)
        verify(base, args.payload.read_bytes(), patched)
        if args.preserve_pac:
            with args.preserve_pac.open("xb") as output:
                output.write(patched)
    except ValueError as error:
        parser.error(str(error))
