import pikepdf
from pathlib import Path


def split_pdf_single(pdf_file: Path, output_dir: Path, pages_per_split: int = 50):
    pdf = pikepdf.open(pdf_file)
    total = len(pdf.pages)
    stem = pdf_file.stem

    file_output_dir = output_dir / stem
    file_output_dir.mkdir(parents=True, exist_ok=True)

    pack_number = 1
    for start in range(0, total, pages_per_split):
        end = min(start + pages_per_split, total)
        dst = pikepdf.new()
        for i in range(start, end):
            dst.pages.append(pdf.pages[i])

        output_path = file_output_dir / f"{stem}_{pack_number}.pdf"
        dst.save(output_path)
        print(f"Created: {output_path}")
        pack_number += 1

    pdf.close()
    print(f"\nDone! Split '{pdf_file.name}' into {pack_number - 1} pack(s)")


def split_pdf_batch(input_dir: Path, output_dir: Path, pages_per_split: int = 50):
    pdf_files = list(input_dir.glob("*.pdf"))
    if not pdf_files:
        print(f"No PDF files found in: {input_dir}")
        return

    for pdf_file in pdf_files:
        split_pdf_single(pdf_file, output_dir, pages_per_split)


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent.parent
    output_dir = base_dir / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Option 1: Specific file
    specific_file = Path(r"E:\PR_2024_0391_MV_CARMEL_sg.pdf")

    if specific_file.exists():
        split_pdf_single(specific_file, output_dir)
    else:
        print(f"File not found: {specific_file}")

    # Option 2: Batch mode (uncomment to use)
    # input_dir = base_dir / "input"
    # split_pdf_batch(input_dir, output_dir)