from pdf2docx import Converter
import os

def pdf_to_word(input_folder: str, output_folder: str):
    """
    Mengonversi semua file PDF di folder input menjadi file Word (DOCX) di folder output.

    Args:
        input_folder (str): Path folder sumber yang berisi file PDF.
        output_folder (str): Path folder tujuan untuk menyimpan file Word.
    """
    # Pastikan folder output ada
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    fail_count = 0
    file_count = 0
    success_count = 0
    # Loop semua file di folder input
    for file_name in os.listdir(input_folder):
        if file_name.endswith('.pdf'):
            input_path = os.path.join(input_folder, file_name)
            output_path = os.path.join(output_folder, file_name.replace('.pdf', '.docx'))

            try:
                print(f"Processing file: {input_path}")
                # Konversi PDF ke Word dengan pdf2docx
                cv = Converter(input_path)
                cv.convert(output_path, start=0, end=None)  # Konversi semua halaman
                cv.close()

                success_count += 1
                print(f"[INFO] Successfully converted: {file_name.replace('.pdf', '.docx')}")
            except Exception as e:
                fail_count += 1
                print(f"[ERROR] Error processing file {file_name}: {e}")
                continue

            file_count += 1
    
    print(f"[INFO] Total processing files : {file_count}")
    print(f"[INFO] Total successfully converted : {success_count}")
    print(f"[INFO] Total fail converted : {fail_count}")
    if success_count >= 1:
        print(f"[INFO] See the result in {output_folder}")