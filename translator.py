import argostranslate.package
import argostranslate.translate

def setup_bahasa(dari_kode, ke_kode):
    # Mengupdate daftar paket bahasa (butuh internet hanya saat pertama kali instalasi)
    argostranslate.package.update_package_index()
    paket_tersedia = argostranslate.package.get_available_packages()

    # Mencari paket bahasa yang sesuai
    paket_pilihan = next(
        filter(lambda x: x.from_code == dari_kode and x.to_code == ke_kode, paket_tersedia),
        None
    )

    if paket_pilihan:
        print(f"Mengunduh dan memasang paket bahasa {dari_kode} -> {ke_kode}...")
        argostranslate.package.install_from_path(paket_pilihan.download())
        print("Instalasi paket selesai!\n")

def terjemahan_offline():
    dari_bahasa = "id" # Indonesia
    ke_bahasa = "en" #Inggris

    # Cek apakah bahasa sudah terpasang di lokal; jika belum, pasang otommatis
    bahasa_terpasang = argostranslate.translate.get_installed_languages()
    kode_terpasang = [lang.code for lang in bahasa_terpasang]

    if dari_bahasa not in kode_terpasang or ke_bahasa not in kode_terpasang:
        setup_bahasa(dari_bahasa, ke_bahasa)

    print("=== Program Translate Offline (Tanpa Internet / Anti Blokir) ===")
    while True:
        teks = input("\nMasukan teks Indonesia (ketik 'keluar' untuk berhenti):")
        if teks.lower() == 'keluar':
            break

        hasil = argostranslate.translate.translate(teks, dari_bahasa, ke_bahasa)
        print(f"Hasil (EN): {hasil}")

        hasil = argostranslate.translate.translate(teks, dari_bahasa, ke_bahasa)
        print(f"Hasil (EN): {hasil}")
        print(f"Info: {len(teks)} karakter diterjemahkan.")  # BARU
        
if __name__ == "__main__":
    terjemahan_offline()