import argparse, sys, os
from lib import pdf_merge, pdf_to_word

def main():
    # Buat objek ArgumentParser
    parser = argparse.ArgumentParser(description="PDF Tools - For managing PDF files")

    # Cek versi program
    parser.add_argument(
        "-v", "--version", action="version", version="PDF Tool 1.0"
    )

    parser.add_argument(
        "-a", "--action", 
        choices=["merge", "pdftoword", "pdftojpg"], 
        help="Select one of the available options", 
        required=True, 
    )
    
    parser.add_argument(
        "-i", "--input", 
        type=str, 
        help="Enter the name of the source folder that stores the PDF files to be processed", 
        required=True, 
        metavar="folder_path"
    )

    parser.add_argument(
        "-o", "--output", 
        type=str, 
        help="Enter the name of the output folder where the processed files will be saved (default: Output)", 
        default="Output",
        metavar="folder_path"
    )

    parser.add_argument(
        "-fr", "--filename-result",
        type=str,
        help="Specify the name of the resulting file (default: merged.pdf for merge action)",
        default="result.pdf",
        metavar="file_name"
    )

    # Jika tidak ada argumen yang diberikan, tampilkan pesan bantuan
    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(1)

    # Parse argumen
    args = parser.parse_args()
    if args.action == "merge":
        result_path = os.path.join(args.output, args.filename_result)
        merge_is_success = pdf_merge(args.input, result_path)

        if merge_is_success["is_success"]:
            print(f"[INFO] {merge_is_success['message']}")
            print(f"[INFO] See the result in {os.path.abspath(result_path)}")
        else:
            print("[ERROR] ", merge_is_success["message"])
    elif args.action == "pdftoword":
        pdf_to_word(args.input, args.output)

if __name__ == "__main__":
    main()