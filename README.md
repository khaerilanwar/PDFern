# PDFern

PDFern adalah sebuah proyek Python yang menyediakan berbagai utilitas untuk mengelola dan memproses file PDF dengan mudah dan efisien.

## Fitur
- **Merge PDF**: Menggabungkan beberapa file PDF menjadi satu file.
- **Convert PDF to Word**: Mengonversi file PDF ke format Word (DOCX) dengan mempertahankan tata letak dan styling.

## Persyaratan
- Python 3.8 atau lebih baru

## Instalasi
1. Clone repository ini:
   ```bash
   git clone <repository-url>
   ```
2. Masuk ke direktori proyek:
   ```bash
   cd pdfern
   ```
3. Buat virtual environment dan aktifkan:
   ```bash
   python -m venv .env
   .env\Scripts\activate  # Untuk Windows
   source .env/bin/activate  # Untuk Mac/Linux
   ```
4. Instal dependensi dari `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

## Cara Penggunaan

### 1. Menggabungkan File PDF
Untuk menggabungkan beberapa file PDF menjadi satu:
1. Tentukan folder atau path absolut yang berisi file PDF sebagai input (wajib).
2. Tentukan folder atau path absolut untuk menyimpan file hasil (opsional, default: folder `Output` di lokasi program).
3. Gunakan argumen opsional `--filename-result` untuk menentukan nama file hasil (default: `result.pdf`).
4. Jalankan perintah berikut:
   ```bash
   python main.py -a merge -i <input_path> -o <output_path> --filename-result <custom_name.pdf>
   ```
5. File hasil penggabungan akan disimpan di lokasi yang ditentukan.

### 2. Mengonversi PDF ke Word
Untuk mengonversi file PDF ke Word (DOCX):
1. Tentukan folder atau path absolut yang berisi file PDF sebagai input (wajib).
2. Tentukan folder atau path absolut untuk menyimpan file hasil (opsional, default: folder `Output` di lokasi program).
3. Jalankan perintah berikut:
   ```bash
   python main.py -a pdftoword -i <input_path> -o <output_path>
   ```
4. File hasil konversi akan disimpan di lokasi yang ditentukan dengan nama yang sama tetapi dengan ekstensi `.docx`.

## Argumen yang Tersedia
Berikut adalah daftar argumen yang dapat digunakan:

| Argumen            | Deskripsi                                                                 |
|--------------------|---------------------------------------------------------------------------|
| `-a`, `--action`   | Aksi yang akan dijalankan. Pilihan: `merge`, `pdftoword`, `pdftojpg`.     |
| `-i`, `--input`    | Path folder atau file input yang akan diproses (wajib).                  |
| `-o`, `--output`   | Path folder untuk menyimpan hasil proses (opsional, default: `Output`).  |
| `-fr`, `--filename-result` | Nama file hasil untuk aksi `merge` (default: `result.pdf`).         |

### Contoh Kombinasi Argumen
1. **Menggabungkan PDF dengan nama hasil kustom:**
   ```bash
   python main.py -a merge -i /path/to/input -o /path/to/output --filename-result custom_name.pdf
   ```
2. **Mengonversi PDF ke Word:**
   ```bash
   python main.py -a pdftoword -i /path/to/input -o /path/to/output
   ```

## Cara Compile Program ke File EXE

Untuk mengonversi program ini menjadi file executable (EXE), Anda dapat menggunakan library `pyinstaller`. Berikut langkah-langkahnya:

1. Pastikan `pyinstaller` sudah terinstal:
   ```bash
   pip install pyinstaller
   ```

2. Jalankan perintah berikut untuk membuat file EXE:
   ```bash
   pyinstaller --onefile main.py
   ```

3. File EXE akan dihasilkan di folder `dist` dengan nama `main.exe`.

4. Pindahkan file EXE ke lokasi yang diinginkan dan jalankan:
   ```bash
   dist\main.exe -a merge -i source -o target
   ```

Catatan:
- Gunakan opsi `--onefile` untuk menghasilkan satu file EXE.
- Gunakan opsi tambahan seperti `--noconsole` jika Anda tidak ingin jendela console muncul saat menjalankan program.

## Struktur Proyek
```
main.py                # File utama untuk menjalankan program
lib/
    pdfmerge.py        # Modul untuk menggabungkan file PDF
    pdftoword.py       # Modul untuk mengonversi file PDF ke Word
```

## Kontribusi
Jika Anda ingin berkontribusi pada proyek ini, silakan buat pull request atau laporkan masalah melalui [Issues](https://github.com/khaerilanwar/PDFern/issues).

## Lisensi
Proyek ini dilisensikan di bawah [MIT License](LICENSE).
