"""Convert between .docx and .md using pandoc."""
import argparse
import subprocess
import sys
from pathlib import Path


def docx_to_md(input_path: str, output_path: str) -> None:
    input_p = Path(input_path)
    output_p = Path(output_path)
    media_dir = output_p.parent / "media"
    output_p.parent.mkdir(parents=True, exist_ok=True)

    result = subprocess.run(
        [
            "pandoc", str(input_p),
            "-o", str(output_p),
            "--wrap=none",
            f"--extract-media={media_dir}",
        ],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"pandoc error: {result.stderr}", file=sys.stderr)
        sys.exit(1)
    print(f"Converted: {input_p} → {output_p}")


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
    parser = argparse.ArgumentParser(description="Convert between .docx and .md")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("docx-to-md", help="Convert .docx to .md")
    p1.add_argument("input", help="Input .docx file")
    p1.add_argument("output", help="Output .md file")

    p2 = sub.add_parser("md-to-docx", help="Convert .md to .docx")
    p2.add_argument("input", help="Input .md file")
    p2.add_argument("output", help="Output .docx file")

    args = parser.parse_args()

    if args.cmd == "docx-to-md":
        docx_to_md(args.input, args.output)
    elif args.cmd == "md-to-docx":
        md_to_docx(args.input, args.output)


if __name__ == "__main__":
    main()
