# MOTRIVA — Intelligent Vehicle Diagnostic System

MOTRIVA merupakan aplikasi sistem pakar berbasis web yang dikembangkan untuk membantu pengguna mengidentifikasi kemungkinan kerusakan kendaraan berdasarkan gejala yang dialami. Aplikasi ini menerapkan metode **Forward Chaining** untuk melakukan penalaran berdasarkan fakta atau gejala yang dipilih pengguna dan mencocokkannya dengan basis pengetahuan yang tersedia.

Proyek ini dikembangkan sebagai bagian dari tugas Ujian Akhir Semester (UAS) mata kuliah Sistem Cerdas.

## Fitur Utama

- **Dashboard:** Menampilkan ringkasan basis pengetahuan dan informasi sistem.
- **Diagnosis Kendaraan:** Mengidentifikasi kandidat komponen bermasalah berdasarkan gejala yang dipilih.
- **Hasil Diagnosis:** Menampilkan kategori kerusakan, komponen, gejala yang cocok, persentase kecocokan, dan langkah pemeriksaan.
- **Riwayat dan Laporan:** Menyimpan riwayat diagnosis selama sesi aplikasi dan menyediakan informasi laporan.
- **Basis Pengetahuan:** Menampilkan data kategori, gejala, dan komponen dari dataset.
- **Metode dan Penalaran:** Menjelaskan proses inferensi menggunakan Forward Chaining.
- **Tentang MOTRIVA:** Menampilkan informasi aplikasi dan sumber dataset.

## Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Framework antarmuka web |
| Pandas | Pengolahan data |
| Pillow | Dukungan pemrosesan gambar |
| Forward Chaining | Metode penalaran sistem pakar |
| JSON | Penyimpanan basis pengetahuan |

## Metode Sistem

MOTRIVA menggunakan metode **Forward Chaining**, yaitu metode penalaran yang dimulai dari fakta yang diketahui untuk menghasilkan kesimpulan berdasarkan aturan atau informasi dalam basis pengetahuan.

Alur proses sistem:

1. Pengguna memilih gejala kendaraan.
2. Sistem membaca gejala yang dipilih sebagai fakta awal.
3. Mesin inferensi mencocokkan fakta dengan basis pengetahuan.
4. Sistem menghasilkan kandidat komponen berdasarkan kecocokan gejala.
5. Hasil diagnosis ditampilkan kepada pengguna beserta informasi pendukung.

Persentase kecocokan menunjukkan tingkat kesesuaian gejala yang dipilih dengan data pada basis pengetahuan, bukan probabilitas atau kepastian kerusakan kendaraan.

## Dataset dan Sumber Data

MOTRIVA menggunakan **Automotive Faults Dataset** yang dibuat oleh Peter Obike dan dipublikasikan melalui Zenodo.

- **Nama:** Automotive Faults Dataset
- **Penulis:** Peter Obike
- **Repository:** Zenodo
- **DOI:** 10.5281/zenodo.15626055
- **Jumlah data:** 99 records
- **Jumlah kategori:** 13 kategori
- **Jumlah gejala unik:** 143 gejala
- **Lisensi:** Creative Commons Attribution 4.0 International (CC BY 4.0)

Sumber dataset: https://zenodo.org/records/15626055

Dataset digunakan sebagai sumber basis pengetahuan untuk mendukung proses pencocokan gejala dan penalaran sistem.

## Struktur Proyek

```text
motriva/
├── app.py
├── services.py
├── knowledge_base.py
├── inference_engine.py
├── requirements.txt
├── README.md
├── data/
│   └── automotive_faults.json
├── assets/
│   └── categories/
├── .streamlit/
│   └── config.toml
└── ui/
    ├── __init__.py
    ├── theme.py
    ├── components.py
    ├── pages.py
    └── state.py
```

## Instalasi dan Menjalankan Aplikasi

### 1. Clone repository

```bash
git clone https://github.com/BagusDananjaya1922/motriva.git
cd motriva
```

Ganti `USERNAME` dengan username GitHub pemilik repository.

### 2. Buat virtual environment

```bash
python -m venv .venv
```

### 3. Aktifkan virtual environment

Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Instal dependensi

```bash
pip install -r requirements.txt
```

### 5. Jalankan aplikasi

```bash
streamlit run app.py
```

Aplikasi dapat diakses melalui browser pada alamat:

```text
http://localhost:8501
```

## Batasan Sistem

- Hasil diagnosis bergantung pada gejala dan data yang tersedia dalam basis pengetahuan.
- Kandidat diagnosis merupakan hasil pencocokan gejala, bukan diagnosis teknis yang pasti.
- Dataset yang digunakan bersifat umum dan tidak secara khusus merepresentasikan seluruh jenis kendaraan di Indonesia.
- Pemeriksaan langsung oleh mekanik tetap diperlukan untuk memastikan kondisi kendaraan.

## Pengembang

**MOTRIVA — Intelligent Vehicle Diagnostic System**

Proyek Ujian Akhir Semester (UAS)  
Mata Kuliah: Sistem Cerdas

## Lisensi dan Atribusi

Dataset yang digunakan dalam proyek ini berasal dari Automotive Faults Dataset oleh Peter Obike, tersedia di Zenodo dengan DOI 10.5281/zenodo.15626055 dan dilisensikan di bawah Creative Commons Attribution 4.0 International (CC BY 4.0).

Penggunaan dataset tetap mempertahankan atribusi kepada pembuat aslinya sesuai ketentuan lisensi.