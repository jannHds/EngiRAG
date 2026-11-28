"""Run one Sprint 1 extraction experiment and save raw output.

Usage examples:
  python run_extraction.py --tool docling --input data/corpus/originals/DOC-001_....pdf
  python run_extraction.py --tool tesseract --language ara --input data/corpus/originals/DOC-003_....png
  python run_extraction.py --tool pdfplumber --input data/corpus/originals/DOC-001_....pdf

Outputs are written to experiments/document_processing/outputs/.
The script prints one JSON line with runtime and peak RAM.
"""

import argparse
import json
import resource
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUTPUTS = ROOT / "experiments" / "document_processing" / "outputs"


def peak_ram_mb():
    # ru_maxrss is KiB on Linux.
    return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, 1)


def run_docling(source: Path, stem: str):
    from docling.document_converter import DocumentConverter, PdfFormatOption
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import PdfPipelineOptions

    pipeline_options = PdfPipelineOptions(
        do_ocr=False,
        do_table_structure=True,
        generate_page_images=False,
    )
    converter = DocumentConverter(
        format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)}
    )
    result = converter.convert(str(source))
    document = result.document
    (OUTPUTS / f"{stem}.docling.md").write_text(document.export_to_markdown(), encoding="utf-8")
    (OUTPUTS / f"{stem}.docling.json").write_text(
        json.dumps(document.export_to_dict(), ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (OUTPUTS / f"{stem}.docling.txt").write_text(document.export_to_text(), encoding="utf-8")
    return [f"{stem}.docling.md", f"{stem}.docling.json", f"{stem}.docling.txt"]


def run_tesseract(source: Path, stem: str, language: str):
    base = OUTPUTS / f"{stem}.tesseract"
    command = ["tesseract", str(source), str(base), "-l", language, "--psm", "6"]
    completed = subprocess.run(command, capture_output=True, text=True, check=False)
    if completed.returncode != 0:
        raise RuntimeError(completed.stderr.strip())
    # Also save the word-level TSV when available (contains per-word confidence).
    tsv_base = OUTPUTS / f"{stem}.tesseract_words"
    subprocess.run(
        ["tesseract", str(source), str(tsv_base), "-l", language, "--psm", "6", "tsv"],
        capture_output=True, text=True, check=False,
    )
    return [f"{stem}.tesseract.txt", f"{stem}.tesseract_words.tsv"]


def run_pdfplumber(source: Path, stem: str):
    import pdfplumber

    pages = []
    with pdfplumber.open(str(source)) as pdf:
        for index, page in enumerate(pdf.pages):
            pages.append(f"\n--- PDF page index {index} ---\n")
            pages.append(page.extract_text() or "")
            for table_index, table in enumerate(page.extract_tables() or []):
                pages.append(f"\n[TABLE {table_index} on PDF page index {index}]")
                for row in table:
                    pages.append(" | ".join("" if cell is None else str(cell) for cell in row))
    target = OUTPUTS / f"{stem}.pdfplumber.txt"
    target.write_text("\n".join(pages), encoding="utf-8")
    return [target.name]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tool", choices=["docling", "tesseract", "pdfplumber"], required=True)
    parser.add_argument("--input", required=True)
    parser.add_argument("--language", default="eng")
    args = parser.parse_args()

    source = (ROOT / args.input).resolve() if not Path(args.input).is_absolute() else Path(args.input)
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    stem = source.stem
    started = time.perf_counter()
    if args.tool == "docling":
        outputs = run_docling(source, stem)
    elif args.tool == "tesseract":
        outputs = run_tesseract(source, stem, args.language)
    else:
        outputs = run_pdfplumber(source, stem)
    record = {
        "tool": args.tool,
        "input": str(source.relative_to(ROOT)),
        "language": args.language if args.tool == "tesseract" else None,
        "runtime_seconds": round(time.perf_counter() - started, 3),
        "peak_ram_mb_process": peak_ram_mb(),
        "outputs": outputs,
        "python": sys.version.split()[0],
    }
    print(json.dumps(record, ensure_ascii=False))


if __name__ == "__main__":
    main()
