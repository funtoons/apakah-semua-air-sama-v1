"""Entry for the make.fun bounty 'Apakah semua air sama?'.

Writes one Indonesian line (at most 140 characters) to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Tidak: air laut 35 gram garam per liter tak bisa diminum; "
    "air mata jauh lebih encer, tapi tetap harus ditelan."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
