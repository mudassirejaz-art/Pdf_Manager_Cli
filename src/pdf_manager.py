import argparse
from PyPDF2 import PdfReader, PdfWriter
import sys
import os

def merge_pdfs(files, output):
    writer = PdfWriter()
    for f in files:
        reader = PdfReader(f)
        for page in reader.pages:
            writer.add_page(page)
    with open(output, 'wb') as out_f:
        writer.write(out_f)
    print(f"Merged PDFs saved to {output}")

def split_pdf(file, pages, output):
    reader = PdfReader(file)
    writer = PdfWriter()
    start, end = map(int, pages.split('-'))
    for i in range(start-1, end):
        writer.add_page(reader.pages[i])
    with open(output, 'wb') as out_f:
        writer.write(out_f)
    print(f"Split PDF saved to {output}")

def rotate_pdf(file, angle, output):
    reader = PdfReader(file)
    writer = PdfWriter()
    for page in reader.pages:
        page.rotate(int(angle))
        writer.add_page(page)
    with open(output, 'wb') as out_f:
        writer.write(out_f)
    print(f"Rotated PDF saved to {output}")

def main():
    parser = argparse.ArgumentParser(description="PDF Manager CLI Tool")
    parser.add_argument('--merge', nargs='+', help='Files to merge')
    parser.add_argument('--split', help='File to split')
    parser.add_argument('--pages', help='Page range for split, e.g. 1-5')
    parser.add_argument('--rotate', help='File to rotate')
    parser.add_argument('--angle', help='Angle to rotate, e.g. 90')
    parser.add_argument('-o', '--output', required=True, help='Output file')

    args = parser.parse_args()

    try:
        if args.merge:
            merge_pdfs(args.merge, args.output)
        elif args.split:
            if not args.pages:
                print("Error: --pages required for split")
                sys.exit(1)
            split_pdf(args.split, args.pages, args.output)
        elif args.rotate:
            if not args.angle:
                print("Error: --angle required for rotate")
                sys.exit(1)
            rotate_pdf(args.rotate, args.angle, args.output)
        else:
            print("No valid operation provided")
            sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
