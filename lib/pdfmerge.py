import os
from typing import Dict, Any
import fitz

def pdf_merge(input_folder: str, output_file: str) -> Dict[str, Any]:
    try:
        input_files = [
            os.path.join(input_folder, f)
            for f in os.listdir(input_folder)
            if f.endswith('.pdf')
        ]

        # Buat dokumen PDF baru untuk hasil penggabungan
        merged_pdf = fitz.open()
        file_counter = 1  # Inisialisasi nomor urut file
        for file in input_files:
            filename = os.path.basename(file)
            try:
                pdf = fitz.open(file)  # Buka file PDF

                # Tambahkan setiap halaman dari file PDF ke dokumen hasil
                for page_num in range(len(pdf)):  # Iterasi melalui halaman
                    merged_pdf.insert_pdf(pdf, from_page=page_num, to_page=page_num)

                # Cetak nomor urut untuk file yang berhasil ditambahkan
                print(f"[INFO] {str(file_counter).zfill(4)}. Added PDF File: {filename}")
                file_counter += 1  # Increment nomor urut
            except Exception as pdf_error:
                # Cetak nomor urut untuk file yang dilewati
                print(f"[ERROR] {str(file_counter).zfill(4)}. Skipping invalid PDF file: {filename}. Error: {pdf_error}")
                continue  # Lanjutkan ke file berikutnya jika ada error

        # Buat direktori output jika belum ada
        if not os.path.exists(os.path.dirname(output_file)):
            os.makedirs(os.path.dirname(output_file))

        # Simpan file hasil penggabungan
        merged_pdf.save(output_file)
        merged_pdf.close()

        return {"is_success": True, "message": "The files have been merged!"}
    except Exception as e:
        return {"is_success": False, "message": str(e)}