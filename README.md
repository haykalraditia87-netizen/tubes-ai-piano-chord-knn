# AI Virtual Piano Chord berbasis Gestur Jari menggunakan K-Nearest Neighbors (KNN)

Proyek Tugas Besar Mata Kuliah Kecerdasan Buatan (Tahun Akademik 2026-2027) — Universitas Telkom.

## Anggota Kelompok
1. **Nama Anggota 1** (NIM) - Kontribusi: ...
2. **Nama Anggota 2** (NIM) - Kontribusi: ...
3. **Nama Anggota 3** (NIM) - Kontribusi: ...

## Deskripsi Sistem
Aplikasi ini mendeteksi bentuk gestur jari tangan secara *real-time* melalui webcam dan menerjemahkannya menjadi nada akor piano berkelanjutan (*continuous sustain*).
* **Ekstraksi Fitur:** MediaPipe Hands mengekstrak 21 titik sendi (*landmarks*) tangan, lalu dinormalisasi terhadap titik pergelangan tangan (*wrist*) dan skala jarak terjauh sehingga tahan terhadap pergeseran posisi dan jarak kamera (*translation & scale invariant*), menghasilkan 42 fitur numerik $(x, y)$.
* **Klasifikasi AI:** Algoritma **K-Nearest Neighbors (KNN)** diimplementasikan secara langsung menggunakan perhitungan jarak **Euclidean** dan *majority voting* ($K=5$).
* **Sintesis Audio:** Menggunakan pembangkit gelombang harmonik *real-time* (`sounddevice`) untuk menghasilkan suara piano dengan transisi *fade-in/fade-out* halus.

## Daftar Gestur Jari (Mapping Chord)
*(Sesuaikan daftar ini dengan gestur tangan yang Anda rekam di dataset)*
* **Chord C:** ... (1 jari telunjuk)
* **Chord G:** ... (2 jari peace)
* **Chord Am:** ... (3 jari)
* **Chord F:** ... (4 jari)
* **Chord Em:** ... (mengepal)
* **Chord D:** ... (jari kelingking)
* **Netral:** Telapak tangan terbuka santai (menghentikan nada / posisi istirahat)

## Cara Menjalankan Proyek
Pastikan **Python 3.10 atau 3.11** sudah terpasang di komputer Anda.

1. **Clone atau Unduh Repositori ini:**
   ```bash
   git clone [https://github.com/USERNAME_ANDA/NAMA_REPO_ANDA.git](https://github.com/USERNAME_ANDA/NAMA_REPO_ANDA.git)
   cd NAMA_REPO_ANDA