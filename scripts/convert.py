"""Convert .md to .docx using pandoc (entregable en Word)."""
import argparse
import subprocess
import sys
from pathlib import Path


def md_to_docx(input_path: str, output_path: str) -> None:
    input_p = Path(input_path)
    output_p = Path(output_path)
    output_p.parent.mkdir(parents=True, exist_ok=True)

    result = subprocess.run(
        ["pandoc", str(input_p), "-o", str(output_p)],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"pandoc error: {result.stderr}", file=sys.stderr)
        sys.exit(1)
    print(f"Converted: {input_p} → {output_p}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert .md to .docx")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("md-to-docx", help="Convert .md to .docx")
    p.add_argument("input", help="Input .md file")
    p.add_argument("output", help="Output .docx file")

    args = parser.parse_args()

    if args.cmd == "md-to-docx":
        md_to_docx(args.input, args.output)


if __name__ == "__main__":
    main()
