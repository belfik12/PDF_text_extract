import argparse
import pdfplumber

def extract_text_from_pages(pdf_path, pages, output_path):
    all_text = []
    with pdfplumber.open(pdf_path) as pdf:
        for page_num in pages:
            # pdfplumber uses zero-based index
            if 0 <= page_num - 1 < len(pdf.pages):
                page = pdf.pages[page_num - 1]
                text = page.extract_text()
                if text:
                    all_text.append(text)
            else:
                print(f"Warning: Page {page_num} is out of range.")
    
    combined_text = "\n\n".join(all_text)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(combined_text)
    
    print(f"✅ Text extracted and saved to '{output_path}'")

def main():
    parser = argparse.ArgumentParser(description="Extract text from specific PDF pages into a UTF-8 text file.")
    parser.add_argument("--pdf", required=True, help="Path to input PDF file")
    parser.add_argument("--pages", nargs="+", type=int, required=True, help="Page numbers to extract (1-based)")
    parser.add_argument("--output", required=True, help="Output text file path")
    
    args = parser.parse_args()
    extract_text_from_pages(args.pdf, args.pages, args.output)

if name == "main":
    main()
