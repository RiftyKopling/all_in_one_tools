# Penjelasan Proyek "All-in-One File Compressor & Image-to-PDF Tool"

Aplikasi **Streamlit** ringan untuk mengelola file dan gambar, dengan kemampuan:

- **Mengompres file** (PDF, gambar, PowerPoint, video, audio)
- **Menggabungkan gambar menjadi PDF** dengan editor bawaan (rotasi & crop)
- **Memotong (crop) halaman PDF**
- **Menghasilkan kode QR** statis
- *(Fitur baru yang direncanakan: mengubah file dokumen seperti `.docx` dan `.pdf` menjadi Markdown dengan [MarkItDown](https://github.com/microsoft/markitdown))*

---

## 1. Ringkasan

Proyek ini dibangun dengan **Python** dan **Streamlit** sebagai UI. Seluruh logika bisnis berada di folder `backend/`, dipisahkan dari UI di `app.py`. Prinsipnya: **UI hanya menampilkan dan memanggil fungsi di backend**. Setiap fitur memiliki modul backend sendiri.

---

## 2. Teknologi

| Komponen | Teknologi | Keterangan |
|-----------|-----------|------------|
| Framework UI | Streamlit | Aplikasi web interaktif, drag-and-drop file upload |
| Manipulasi PDF | PyMuPDF (pymupdf) | Kompresi PDF, crop PDF, info PDF |
| Pemrosesan gambar | Pillow (PIL) | Resize, crop, rotate, re-encode, pembentukan PDF dari gambar |
| Kompresi video/audio | `ffmpeg` (subprocess) | Transcoding video (H.264/AAC) dan audio (MP3, AAC, WAV, FLAC, dsb) |
| QR Code | `qrcode` + Pillow | Generate kode QR dari teks/URL |
| Konversi dokumen → Markdown (rencana) | MarkItDown | Pustaka Microsoft untuk mengubah `.docx`, `.pdf`, `.pptx`, dll ke Markdown |

---

## 3. Fitur yang Sudah Ada

### 3.1 Tab "Kompres File"

Mengupload dan mengompres file sesuai jenis:

- **PDF** — mengecilkan & mengompres ulang gambar yang tersimpan di dalam PDF (via PyMuPDF + Pillow).
- **Gambar (JPG/PNG)** — resize + re-encode JPEG dengan kualitas yang dipilih.
- **PowerPoint (.pptx)** — mengekstrak media, mengompres gambar di `ppt/media/`, lalu zip ulang menjadi file PPTX baru.
- **Video** — transcode dengan ffmpeg (codec H.264/AAC), diatur dengan CRF.
- **Audio** — resize/re-encode dengan bitrate atau konversi ke MP3 (pilihan bitrate dan flag `convert_to_mp3`).

### 3.2 Tab "Images → PDF"

Fitur unik untuk menggabungkan beberapa gambar menjadi satu PDF:

1. Upload beberapa file PNG/JPG.
2. Setiap gambar dapat diedit (rotasi 90°/-90°/180°, crop dengan koordinat piksel).
3. Pengaturan output: layout (1 atau 2 gambar per halaman), orientasi (portrait/landscape), margin (mm), dan kualitas gambar.
4. Generate PDF multi-halaman dan download.

### 3.3 Tab "Potong PDF"

Mengupload PDF, menampilkan info (jumlah halaman, ukuran halaman), dan memotong tepi halaman berdasarkan persentase (misalnya untuk menghapus watermark). Ada preview sebelum/after crop.

### 3.4 Tab "QR Generator"

Input teks/URL → generate kode QR statis dengan opsi ukuran kotak, border, warna, dan presets warna.

---

## 4. Arsitektur & Struktur Proyek

```
all-in-one-tool/
├── app.py                 # UI Streamlit (tabs: Kompres File | Images → PDF | Potong PDF | QR Generator)
├── requirements.txt       # streamlit, pymupdf, pillow, qrcode[pil]
├── Kompresor.bat          # Launcher Windows (opsional)
├── backend/
│   ├── __init__.py
│   ├── pdf_compressor.py
│   ├── image_compressor.py
│   ├── ppt_compressor.py
│   ├── video_compressor.py
│   ├── audio_compressor.py
│   ├── image_to_pdf.py    # Logic edit gambar, komposisi halaman PDF
│   ├── pdf_cropper.py     # Crop PDF, preview, info
│   └── qr_generator.py
└── .streamlit/
    └── config.toml
```

- `app.py` hanya: upload file, memanggil fungsi di `backend/`, menampilkan preview/download.
- Setiap modul di `backend/` adalah fungsi murni (pure functions), tidak ada UI.
- Video/audio dikompres via `subprocess` ke binary `ffmpeg` (tidak memerlukan library Python khusus).

---

## 5. Cara Menjalankan

### Prasyarat

- **Python 3.9+**
- **ffmpeg** (sistem) — untuk kompresi video & audio
  - Windows: `winget install Gyan.FFmpeg` atau unduh dari <https://ffmpeg.org/download.html>
  - Linux: `sudo apt install ffmpeg`
  - macOS: `brew install ffmpeg`

### Instalasi

```bash
git clone <repo-url> all-in-one-tool
cd all-in-one-tool
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
```

### Menjalankan

```bash
streamlit run app.py
```

Buka browser di `http://localhost:8501`.

---

## 6. Fitur Baru yang Direncanakan: Dokumen → Markdown

Tujuan: menambahkan fitur sederhana yang mengubah file dokumen seperti `.docx` dan `.pdf` menjadi format **Markdown** untuk kebutuhan LLM / text analysis.

### 6.1 Pilihan Implementasi

Gunakan pustaka resmi [Microsoft MarkItDown](https://github.com/microsoft/markitdown). Pustaka ini:

- Mendukung konversi `.docx`, `.pdf`, `.pptx`, `.xlsx`, gambar, HTML, dan format teks lainnya ke Markdown.
- Menyediakan CLI (`markitdown file.pdf > output.md`) dan API Python (`MarkItDown().convert("file.pdf").markdown`).

### 6.2 Rencana Implementasi (sederhana)

1. **Tambah dependensi** di `requirements.txt`:
   ```
   markitdown[all]
   ```
   (atau hanya `markitdown[docx, pdf]` jika hanya butuh untuk file tersebut)

2. **Buat modul baru** di `backend/`, misalnya `backend/docx_pdf_to_md.py`:
   ```python
   from markitdown import MarkItDown

   def convert_to_markdown(file_path: str) -> str:
       md = MarkItDown()
       result = md.convert(file_path)
       return result.markdown
   ```

3. **Tambah tab baru** di `app.py` (misalnya "📄 Dokumen → Markdown") dengan file uploader untuk `.docx` dan `.pdf`, tombol convert, dan tombol download hasil Markdown.

4. (Opsional) Aktifkan plugin OCR untuk PDF/DOCX berisi gambar jika diperlukan, atau gunakan Azure Document Intelligence untuk hasil yang lebih baik.

### 6.3 Estimasi Usaha

- **Sederhana**: hanya memakai `MarkItDown` tanpa plugin tambahan → sekitar 0,5–1 hari (instalasi dependensi, modul backend, integrasi UI).
- Jika butuh OCR / struktur field → tambahkan plugin atau layanan Azure, effort meningkat beberapa hari.

---

## 7. Catatan Penting

- Video/audio memerlukan `ffmpeg` terpasang di sistem (bukan hanya Python).
- Proyek ini bersifat umum dan tidak memiliki database; semua data diproses lokal.
- Pola arsitektur: **UI (app.py) → backend (modul murni) → alat/library**.
- Pengembangan fitur baru disarankan: buat modul baru di `backend/`, lalu impor di `app.py`.

---

## 8. Lisensi

MIT License – bebas digunakan, dimodifikasi, dan didistribusikan.
