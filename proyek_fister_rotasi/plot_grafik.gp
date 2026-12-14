set encoding utf8
set terminal pngcairo size 1000,650 enhanced font 'Arial,12'
set grid lw 1 lc rgb "#dddddd"
set key top left box opaque font ',10'

# --- GRAFIK 1: POSISI SUDUT (THETA) VS WAKTU ---
set output 'grafik_dinamika_rotasi.png'
set title "Perbandingan Posisi Sudut Terhadap Waktu (Variasi Massa Beban)"
set xlabel "Waktu t (sekon)"
set ylabel "Posisi Sudut {/Symbol q} (radian)"
set xrange [0:1.55]
set yrange [0:*]

plot 'data_gnuplot_m50g.dat'  using 1:2 with lines dt 2 lw 2 lc rgb "#1f77b4" title "Teori (50g)", \
     'data_gnuplot_m50g.dat'  using 1:3 with lines lw 2 lc rgb "#1f77b4" title "Simulasi (50g)", \
     'data_gnuplot_m50g.dat'  using 1:4 with points pt 7 ps 0.8 lc rgb "#1f77b4" title "Eksperimen (50g)", \
     'data_gnuplot_m100g.dat' using 1:2 with lines dt 2 lw 2 lc rgb "#ff7f0e" title "Teori (100g)", \
     'data_gnuplot_m100g.dat' using 1:3 with lines lw 2 lc rgb "#ff7f0e" title "Simulasi (100g)", \
     'data_gnuplot_m100g.dat' using 1:4 with points pt 5 ps 0.8 lc rgb "#ff7f0e" title "Eksperimen (100g)", \
     'data_gnuplot_m150g.dat' using 1:2 with lines dt 2 lw 2 lc rgb "#2ca02c" title "Teori (150g)", \
     'data_gnuplot_m150g.dat' using 1:3 with lines lw 2 lc rgb "#2ca02c" title "Simulasi (150g)", \
     'data_gnuplot_m150g.dat' using 1:4 with points pt 9 ps 0.8 lc rgb "#2ca02c" title "Eksperimen (150g)"

# --- GRAFIK 2: KECEPATAN SUDUT (OMEGA) VS WAKTU ---
set output 'grafik_kecepatan_sudut.png'
set title "Perbandingan Kecepatan Sudut Terhadap Waktu (Variasi Massa Beban)"
set xlabel "Waktu t (sekon)"
set ylabel "Kecepatan Sudut {/Symbol w} (rad/s)"
set xrange [0:1.55]
set yrange [0:*]

plot 'data_gnuplot_m50g.dat'  using 1:5 with lines dt 2 lw 2 lc rgb "#1f77b4" title "Teori (50g)", \
     'data_gnuplot_m50g.dat'  using 1:6 with lines lw 2 lc rgb "#1f77b4" title "Simulasi (50g)", \
     'data_gnuplot_m50g.dat'  using 1:7 with points pt 7 ps 0.8 lc rgb "#1f77b4" title "Eksperimen (50g)", \
     'data_gnuplot_m100g.dat' using 1:5 with lines dt 2 lw 2 lc rgb "#ff7f0e" title "Teori (100g)", \
     'data_gnuplot_m100g.dat' using 1:6 with lines lw 2 lc rgb "#ff7f0e" title "Simulasi (100g)", \
     'data_gnuplot_m100g.dat' using 1:7 with points pt 5 ps 0.8 lc rgb "#ff7f0e" title "Eksperimen (100g)", \
     'data_gnuplot_m150g.dat' using 1:5 with lines dt 2 lw 2 lc rgb "#2ca02c" title "Teori (150g)", \
     'data_gnuplot_m150g.dat' using 1:6 with lines lw 2 lc rgb "#2ca02c" title "Simulasi (150g)", \
     'data_gnuplot_m150g.dat' using 1:7 with points pt 9 ps 0.8 lc rgb "#2ca02c" title "Eksperimen (150g)"

# --- GRAFIK 3: REGRESI LINEAR TORSI BEBAN VS PERCEPATAN SUDUT ---
set output 'grafik_regresi_torsi.png'
set title "Regresi Linear Torsi Beban Terhadap Percepatan Sudut ({/Symbol t}_{beban} = I{/Symbol a} + {/Symbol t}_f)"
set xlabel "Percepatan Sudut Eksperimen {/Symbol a}_{eks} (rad/s^2)"
set ylabel "Torsi Beban {/Symbol t}_{beban} (N.m)"
set xrange [15:60]
set yrange [0.015:0.08]
set key top left box opaque font ',10'

plot 'data_regresi_torsi.dat' using 1:2 with lines lw 2.2 lc rgb "#d62728" title "Regresi: {/Symbol t} = 1,236x10^{-3}{/Symbol a} + 0,00288 (R^2 = 0,999994)", \
     'data_ringkasan_inersia.dat' using 2:4:3 with xerrorbars pt 7 ps 1.2 lw 1.8 lc rgb "#1f77b4" title "Data Eksperimen (m = 50, 100, 150 g)"

# --- GRAFIK 4: PERBANDINGAN MOMEN INERSIA TERHADAP TEORI ---
set output 'grafik_perbandingan_inersia.png'
set title "Perbandingan Momen Inersia Eksperimen, Terkoreksi Gesekan, dan Regresi"
set xlabel "Massa Beban Gantung m (gram)"
set ylabel "Momen Inersia I (x 10^{-3} kg.m^2)"
set xrange [25:175]
set yrange [1.18:1.42]
set xtics ("50 g" 50, "100 g" 100, "150 g" 150)
set key top right box opaque font ',10'

plot 1.2482 with lines dt 2 lw 2.2 lc rgb "#2ca02c" title "I_{teori} = 1,248 x 10^{-3} kg.m^2", \
     1.2364 with lines dt 4 lw 2.2 lc rgb "#9467bd" title "I_{regresi} = 1,236 x 10^{-3} kg.m^2", \
     'data_ringkasan_inersia.dat' using 1:5:6 with yerrorbars pt 7 ps 1.2 lw 2 lc rgb "#1f77b4" title "I_{eks} (Asumsi Ideal, {/Symbol t}_f = 0)", \
     'data_ringkasan_inersia.dat' using 1:7 with points pt 9 ps 1.4 lc rgb "#ff7f0e" title "I_{koreksi} (Dengan {/Symbol t}_f = 0,0025 N.m)"
unset output
