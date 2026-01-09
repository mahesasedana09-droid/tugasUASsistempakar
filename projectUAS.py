# ==========================================================
# PROYEK UAS SISTEM PAKAR - DIAGNOSA MESIN MOBIL MANUAL
# METODE: FORWARD CHAINING DENGAN VALIDASI LOGIKA
# ==========================================================

def diagnosa_mobil():
    print("====================================================")
    print("   SISTEM PAKAR DIAGNOSA KERUSAKAN MOBIL MANUAL")
    print("====================================================")
    print("Petunjuk: Jawab dengan 'y' (Ya) atau 'n' (Tidak)\n")

    # --- 1. DAFTAR PERTANYAAN SPESIFIK (AKUMULASI) ---
    pertanyaan = {
        "G01": "Apakah ada suara 'klik' tajam saat kunci diputar ke posisi START?",
        "G02": "Apakah lampu dashboard meredup saat mencoba starter?",
        "G03": "Apakah indikator bensin menunjukkan posisi E (Kosong)?",
        "G04": "Apakah knalpot mengeluarkan asap putih pekat?",
        "G05": "Apakah knalpot mengeluarkan asap hitam pekat?",
        "G06": "Apakah knalpot mengeluarkan asap kebiruan?",
        "G07": "Apakah suhu mesin naik hingga zona merah (Overheat)?",
        "G08": "Apakah ada tetesan air radiator di bawah mesin?",
        "G09": "Apakah pedal kopling terasa kosong/sangat ringan saat diinjak?",
        "G10": "Apakah RPM mesin naik tinggi tapi mobil tidak bertambah cepat (Slip)?",
        "G11": "Apakah tercium bau hangus/sangit dari bawah mobil?",
        "G12": "Apakah terdengar suara kasar yang hilang saat pedal kopling dilepas?",
        "G13": "Apakah terdengar suara mendecit nyaring dari kap mesin?",
        "G14": "Apakah mesin terasa tersedat (mbrebet) di kecepatan tinggi?",
        "G15": "Apakah terdengar suara ketukan logam (ngilitik) saat akselerasi?",
        "G16": "Apakah getaran mesin sangat kasar sampai menggetarkan dashboard?",
        "G17": "Apakah sulit memindahkan gigi atau terdengar suara 'grek'?"
    }

    fakta_user = []
    
    # Proses Tanya Jawab
    for kode, teks in pertanyaan.items():
        jawab = input(f"{teks} (y/n): ").lower()
        if jawab == 'y':
            fakta_user.append(kode)

    print("\n" + "="*50)
    print("HASIL ANALISA SISTEM")
    print("="*50)

    # --- 2. VALIDASI KEWAJARAN (LOGIKA TIDAK MASUK AKAL) ---
    # Jika user memilih lebih dari 5 gejala, kemungkinan input asal-asalan
    if len(fakta_user) == 0:
        print("[GAGAL] Anda tidak memilih gejala apapun.")
        print("Solusi: Mohon amati kembali kondisi mobil Anda dengan teliti.")
        return

    if len(fakta_user) > 5:
        print("[PERINGATAN] HASIL TIDAK MASUK AKAL")
        print(f"Anda memilih {len(fakta_user)} gejala sekaligus.")
        print("Saran: Secara teknis, sangat jarang 5+ kerusakan besar terjadi bersamaan.")
        print("Mohon pilih hanya gejala yang benar-benar terasa paling dominan.")
        return

    # --- 3. MESIN INFERENSI & SOLUSI (15 ATURAN) ---
    diagnosa_ditemukan = False
    fakta_set = set(fakta_user)

    # Rule 1: Aki
    if {"G01", "G02"}.issubset(fakta_set):
        print("- KERUSAKAN: Aki Lemah/Soak.")
        print("  SOLUSI: Periksa tegangan aki atau bersihkan korosi pada terminal aki.")
        diagnosa_ditemukan = True

    # Rule 2: Bensin
    if "G03" in fakta_set:
        print("- KERUSAKAN: Bahan Bakar Habis.")
        print("  SOLUSI: Isi bensin segera. Hindari tangki kosong agar fuel pump tidak rusak.")
        diagnosa_ditemukan = True

    # Rule 3: Paking Silinder
    if {"G04", "G07"}.issubset(fakta_set):
        print("- KERUSAKAN: Paking Kepala Silinder Bocor (Gasket).")
        print("  SOLUSI: Segera turun mesin bagian atas, ganti paking silinder.")
        diagnosa_ditemukan = True

    # Rule 4: Campuran Bahan Bakar
    if "G05" in fakta_set:
        print("- KERUSAKAN: Campuran Bahan Bakar Terlalu Kaya.")
        print("  SOLUSI: Bersihkan filter udara atau cek sensor O2.")
        diagnosa_ditemukan = True

    # Rule 5: Ring Piston
    if "G06" in fakta_set:
        print("- KERUSAKAN: Ring Piston Aus atau Seal Katup Bocor.")
        print("  SOLUSI: Lakukan Overhaul mesin dan ganti komponen ring piston.")
        diagnosa_ditemukan = True

    # Rule 6: Radiator
    if {"G07", "G08"}.issubset(fakta_set):
        print("- KERUSAKAN: Kebocoran Sistem Pendingin.")
        print("  SOLUSI: Cek kebocoran pada selang radiator atau kisi-kisi radiator.")
        diagnosa_ditemukan = True

    # Rule 7: Master Kopling
    if {"G09", "G17"}.issubset(fakta_set):
        print("- KERUSAKAN: Master Kopling Bocor.")
        print("  SOLUSI: Ganti seal master kopling atau unit slave cylinder.")
        diagnosa_ditemukan = True

    # Rule 8: Kampas Kopling
    if {"G10", "G11"}.issubset(fakta_set):
        print("- KERUSAKAN: Kampas Kopling Habis (Slip).")
        print("  SOLUSI: Ganti satu set kopling (Plat, Matahari, & Deklaher).")
        diagnosa_ditemukan = True

    # Rule 9: Release Bearing
    if "G12" in fakta_set:
        print("- KERUSAKAN: Release Bearing Kopling Kering/Rusak.")
        print("  SOLUSI: Beri pelumasan atau ganti bearing kopling.")
        diagnosa_ditemukan = True

    # Rule 10: Fan Belt
    if "G13" in fakta_set:
        print("- KERUSAKAN: Fan Belt (Tali Kipas) Kendur/Retak.")
        print("  SOLUSI: Kencangkan setelan fan belt atau ganti dengan yang baru.")
        diagnosa_ditemukan = True

    # Rule 11: Filter Bensin
    if "G14" in fakta_set:
        print("- KERUSAKAN: Filter Bensin Tersumbat.")
        print("  SOLUSI: Ganti filter bensin agar aliran BBM lancar kembali.")
        diagnosa_ditemukan = True

    # Rule 12: Kualitas Bahan Bakar
    if "G15" in fakta_set:
        print("- KERUSAKAN: Engine Knocking (Ngilitik).")
        print("  SOLUSI: Gunakan bahan bakar dengan oktan sesuai spesifikasi mesin.")
        diagnosa_ditemukan = True

    # Rule 13: Engine Mounting
    if "G16" in fakta_set:
        print("- KERUSAKAN: Engine Mounting (Penyangga Mesin) Rusak.")
        print("  SOLUSI: Ganti karet dudukan mesin yang pecah/mati.")
        diagnosa_ditemukan = True

    # Rule 14: Sinkromis
    if {"G17"} == fakta_set: # Kasus khusus sulit pindah gigi saja
        print("- KERUSAKAN: Gigi Sinkromis Transmisi Aus.")
        print("  SOLUSI: Periksa oli transmisi atau servis unit transmisi.")
        diagnosa_ditemukan = True
        
    # Rule 15: Masalah Umum Starter
    if {"G01"} == fakta_set and not {"G02"}.issubset(fakta_set):
        print("- KERUSAKAN: Masalah pada Dinamo Starter.")
        print("  SOLUSI: Servis arang dinamo starter atau solenoid starter.")
        diagnosa_ditemukan = True

    if not diagnosa_ditemukan:
        print("Sistem tidak menemukan diagnosa yang pasti.")
        print("Saran: Bawa kendaraan ke teknisi untuk pengecekan fisik.")

    print("="*50)

if __name__ == "__main__":
    diagnosa_mobil()