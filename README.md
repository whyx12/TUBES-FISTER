# Analisis Dinamika Rotasi dan Penentuan Momen Inersia Katrol

Tugas Besar Fisika Terapan — Simulasi akuisisi data sensor *rotary encoder* inkremental berbasis Arduino (Wokwi), pemodelan numerik metode Euler menggunakan Python, visualisasi ilmiah Gnuplot, dan penyusunan laporan LaTeX.

## Tim Penyusun & Dosen Pembimbing
* **Rasya Wahyu Utomo** (2042261019)
* **Zaim Nazhif Ibadurrahman** (2042261089)
* **Dosen Pembimbing:** Ahmad Radhy, S.Si., M.Si. ([ORCID: 0009-0006-5104-294X](https://orcid.org/0009-0006-5104-294X))
* **Afiliasi:** Program Studi D4 Teknologi Rekayasa Instrumentasi, Departemen Teknik Instrumentasi, Institut Teknologi Sepuluh Nopember (ITS), Surabaya

## Struktur Berkas Repository
* `Laporan_Dinamika_Rotasi.pdf` — Dokumen laporan lengkap hasil kompilasi LaTeX.
* `Laporan_Dinamika_Rotasi.tex` — Kode sumber LaTeX laporan beserta lampiran skrip.
* `encoder_logger.ino` — Kode program mikrokontroler Arduino untuk pencacahan pulsa *rotary encoder* berbasis *hardware interrupt*.
* `analisis_rotasi.py` — Skrip Python untuk perhitungan teoretis, simulasi numerik metode Euler, regresi kurva kuadratik, dan ekspor data.
* `plot_grafik.gp` — Skrip Gnuplot untuk menghasilkan grafik posisi sudut ($\theta$) dan kecepatan sudut ($\omega$) terhadap waktu.
* `data_gnuplot_m50g.dat`, `data_gnuplot_m100g.dat`, `data_gnuplot_m150g.dat` — Data hasil komputasi numerik yang dibaca oleh Gnuplot.
* `skema_eksperimen.png` — Diagram skema mekanis dan akuisisi data sistem katrol.
* `rangkaian_wokwi.png` — Tangkap layar simulasi rangkaian Arduino dan *rotary encoder* pada Wokwi.
* `grafik_dinamika_rotasi.png` — Grafik perbandingan posisi sudut $\theta(t)$ (teori, simulasi, dan eksperimen).
* `grafik_kecepatan_sudut.png` — Grafik perbandingan kecepatan sudut $\omega(t)$ (teori, simulasi, dan eksperimen).

## Alur Eksekusi Program
1. Jalankan simulasi rangkaian `encoder_logger.ino` pada Wokwi untuk merekam pulsa sudut.
2. Jalankan `py analisis_rotasi.py` untuk mengolah data dan menghasilkan berkas `.dat`.
3. Jalankan `gnuplot plot_grafik.gp` untuk merender grafik perbandingan `.png`.
4. Kompilasi `Laporan_Dinamika_Rotasi.tex` menggunakan `pdflatex` untuk menghasilkan dokumen akhir `.pdf`.
