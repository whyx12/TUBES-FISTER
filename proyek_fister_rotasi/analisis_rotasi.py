import os
import numpy as np
import pandas as pd


def simulasi_euler_substep(alpha_sim: float, t: np.ndarray, n_sub: int = 100):
    """Simulasi numerik metode Euler dengan sub-stepping agar galat diskretisasi kecil."""
    theta_sim = np.zeros_like(t)
    omega_sim = np.zeros_like(t)
    dt = t[1] - t[0]
    dt_sub = dt / n_sub

    theta_curr = 0.0
    omega_curr = 0.0
    for i in range(1, len(t)):
        for _ in range(n_sub):
            omega_curr = omega_curr + alpha_sim * dt_sub
            theta_curr = theta_curr + omega_curr * dt_sub
        omega_sim[i] = omega_curr
        theta_sim[i] = theta_curr

    return theta_sim, omega_sim


def muat_atau_simulasi_sensor(m: float, t: np.ndarray, theta_sim: np.ndarray,
                              sigma_noise: float = 0.08):
    """Membaca CSV log serial Wokwi jika tersedia, atau membangkitkan data sensor sintetis."""
    nama_csv = f"data_wokwi_m{int(round(m * 1000))}g.csv"
    if os.path.exists(nama_csv):
        df_csv = pd.read_csv(nama_csv)
        t_csv = df_csv.iloc[:, 0].to_numpy(dtype=float)
        theta_csv = df_csv.iloc[:, 2].to_numpy(dtype=float)
        theta_eks = np.interp(t, t_csv, theta_csv)
        sumber = f"CSV ({nama_csv})"
    else:
        np.random.seed(int(round(m * 1000)))
        noise = np.random.normal(0.0, sigma_noise, size=len(t))
        noise[0] = 0.0  # Kondisi awal pada t = 0 s dimulai dari theta = 0 rad
        theta_eks = np.maximum(0.0, theta_sim + noise)
        sumber = "Simulasi sensor + noise"

    omega_eks = np.gradient(theta_eks, t)
    omega_eks[0] = 0.0  # Kondisi awal dilepas dari keadaan diam (omega_0 = 0)
    return theta_eks, omega_eks, sumber


def main():
    # Parameter Fisika Katrol dan Ketidakpastian Alat Ukur
    M, dM = 0.400, 0.001        # Massa katrol dan ketidakpastiannya (kg)
    R, dR = 0.079, 0.0005       # Jari-jari katrol dan ketidakpastiannya (m)
    dm = 0.001                  # Ketidakpastian massa beban gantung (kg)
    g = 9.81                    # Percepatan gravitasi (m/s^2)
    tau_f = 0.0025              # Torsi gesekan poros model (N.m)
    PPR = 20.0                  # Resolusi rotary encoder KY-040 (pulses/rev)

    # Momen Inersia Teoretis Silinder Pejal dan Rambat Ralatnya
    I_teori = 0.5 * M * (R ** 2)
    dI_teori = np.sqrt((0.5 * (R ** 2) * dM) ** 2 + (M * R * dR) ** 2)

    massa_beban = [0.050, 0.100, 0.150]
    t = np.arange(0.0, 1.55, 0.05)

    print(f"I Teori = {I_teori:.6f} +/- {dI_teori:.6f} kg.m^2 "
          f"(Resolusi sudut KY-040 = {2*np.pi/PPR:.4f} rad/pulsa)\n")

    ringkasan = []
    alphas_eks = []
    taus_beban = []

    for m in massa_beban:
        # 1. Perhitungan Teori Ideal (tau_f = 0)
        alpha_teori = (m * g * R) / (I_teori + m * R ** 2)
        theta_teori = 0.5 * alpha_teori * t ** 2
        omega_teori = alpha_teori * t

        # 2. Simulasi Numerik Metode Euler dengan Sub-stepping (dengan gesekan tau_f)
        alpha_sim = (m * g * R - tau_f) / (I_teori + m * R ** 2)
        theta_sim, omega_sim = simulasi_euler_substep(alpha_sim, t, n_sub=100)

        # 3. Data Eksperimen (CSV Wokwi atau Sensor + Noise Mekanis)
        theta_eks, omega_eks, sumber = muat_atau_simulasi_sensor(m, t, theta_sim)

        # 4. Curve Fitting Kuadratik: theta(t) = a*t^2 + b*t + c -> alpha = 2*a
        koef, cov = np.polyfit(t, theta_eks, 2, cov=True)
        alpha_eks = 2.0 * koef[0]
        d_alpha = 2.0 * np.sqrt(cov[0, 0])

        theta_fit = np.polyval(koef, t)
        ss_res = np.sum((theta_eks - theta_fit) ** 2)
        ss_tot = np.sum((theta_eks - np.mean(theta_eks)) ** 2)
        r2_quad = 1.0 - (ss_res / ss_tot)

        # 5. Penentuan Momen Inersia Eksperimental & Rambat Ralat (Turunan Parsial)
        I_eks = m * (R ** 2) * ((g / (alpha_eks * R)) - 1.0)
        dI_dm = (R ** 2) * ((g / (alpha_eks * R)) - 1.0)
        dI_dR = m * R * ((g / (alpha_eks * R)) - 2.0)
        dI_da = -(m * g * R) / (alpha_eks ** 2)
        dI_eks = np.sqrt((dI_dm * dm) ** 2 + (dI_dR * dR) ** 2 + (dI_da * d_alpha) ** 2)
        galat = abs(I_eks - I_teori) / I_teori * 100.0

        # 6. Momen Inersia Terkoreksi Gesekan Poros & Torsi Beban
        I_kor = ((m * g * R - tau_f) / alpha_eks) - m * (R ** 2)
        galat_kor = abs(I_kor - I_teori) / I_teori * 100.0
        tau_beban = m * (g - alpha_eks * R) * R

        alphas_eks.append(alpha_eks)
        taus_beban.append(tau_beban)

        print(
            f"Massa {m*1000:3.0f}g [{sumber}] | "
            f"a_teori={alpha_teori:.2f} | a_sim={alpha_sim:.2f} | "
            f"a_eks={alpha_eks:.2f}+/-{d_alpha:.2f} (R2={r2_quad:.5f}) | "
            f"I_eks=({I_eks*1e3:.3f}+/-{dI_eks*1e3:.3f})e-3 (Galat={galat:.2f}%) | "
            f"I_kor={I_kor*1e3:.3f}e-3 (Galat={galat_kor:.2f}%)"
        )

        # Simpan 7 kolom ke file .dat untuk Gnuplot
        df = pd.DataFrame({
            't': t,
            'theta_teori': theta_teori,
            'theta_sim': theta_sim,
            'theta_eks': theta_eks,
            'omega_teori': omega_teori,
            'omega_sim': omega_sim,
            'omega_eks': omega_eks,
        })
        df.to_csv(f"data_gnuplot_m{int(round(m*1000))}g.dat", sep='\t', index=False, header=False)

        ringkasan.append({
            'm_g': int(round(m * 1000)),
            'alpha_eks': alpha_eks,
            'd_alpha': d_alpha,
            'tau_beban': tau_beban,
            'I_eks_milli': I_eks * 1e3,
            'dI_eks_milli': dI_eks * 1e3,
            'I_kor_milli': I_kor * 1e3,
            'I_teori_milli': I_teori * 1e3,
        })

    # 7. Regresi Linear Torsi Beban vs Percepatan Sudut: tau_beban = I_reg * alpha + tau_f_eks
    alphas_arr = np.array(alphas_eks)
    taus_arr = np.array(taus_beban)
    slope, intercept = np.polyfit(alphas_arr, taus_arr, 1)
    taus_pred = slope * alphas_arr + intercept
    s_yx = np.sqrt(np.sum((taus_arr - taus_pred) ** 2) / (len(alphas_arr) - 2))
    s_xx = np.sum((alphas_arr - np.mean(alphas_arr)) ** 2)
    dI_reg = s_yx / np.sqrt(s_xx)
    d_tau_f = s_yx * np.sqrt((1.0 / len(alphas_arr)) + (np.mean(alphas_arr) ** 2) / s_xx)
    r2_lin = 1.0 - np.sum((taus_arr - taus_pred) ** 2) / np.sum((taus_arr - np.mean(taus_arr)) ** 2)
    galat_reg = abs(slope - I_teori) / I_teori * 100.0

    print("\n--- Regresi Linear Torsi Beban vs Percepatan Sudut (tau = I*alpha + tau_f) ---")
    print(f"I_regresi = ({slope*1e3:.3f} +/- {dI_reg*1e3:.3f}) x 10^-3 kg.m^2 (Galat = {galat_reg:.2f}%)")
    print(f"tau_f_eks = ({intercept:.5f} +/- {d_tau_f:.5f}) N.m (Model = {tau_f:.5f} N.m)")
    print(f"R^2 regresi linear = {r2_lin:.6f}")

    # Simpan ringkasan dan kurva regresi untuk Gnuplot
    df_ringkas = pd.DataFrame(ringkasan)
    df_ringkas['I_reg_milli'] = slope * 1e3
    df_ringkas.to_csv("data_ringkasan_inersia.dat", sep='\t', index=False, header=False)

    alpha_grid = np.linspace(15.0, 60.0, 50)
    tau_grid = slope * alpha_grid + intercept
    pd.DataFrame({'alpha': alpha_grid, 'tau_fit': tau_grid}).to_csv(
        "data_regresi_torsi.dat", sep='\t', index=False, header=False
    )


if __name__ == "__main__":
    main()
