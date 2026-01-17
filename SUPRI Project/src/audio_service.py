import os
from gtts import gTTS
import time

def bunyikan_pesanan(teks_pesanan):
    """
    Mengubah teks menjadi suara dan memutarnya di server.
    Menggunakan gTTS (Google Text-to-Speech) dan mpg123.
    """
    try:
        print(f"[AUDIO] Memproses suara: {teks_pesanan}")
        
        # Konversi teks ke audio (Bahasa Indonesia)
        tts = gTTS(text=teks_pesanan, lang='id', slow=False)
        
        # Simpan ke file temporary
        filename = "assets/temp_order.mp3"
        tts.save(filename)
        
        # Putar audio menggunakan mpg123 (harus terinstall di Linux/Ubuntu)
        # Jika di Windows, ganti 'mpg123' dengan player lain atau library playsound
        exit_code = os.system(f"mpg123 -q {filename}")
        
        if exit_code != 0:
            print("[ERROR] Gagal memutar audio. Pastikan mpg123 terinstall.")
        
        # Hapus file setelah diputar untuk hemat storage
        # time.sleep(1) # Tunggu sebentar
        # os.remove(filename) 
        
    except Exception as e:
        print(f"[ERROR] Terjadi kesalahan pada Audio Service: {e}")