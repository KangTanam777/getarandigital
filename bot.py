import time
import urllib.request
import urllib.parse
import os
import datetime

def lepaskan_getaran(teks):
    params = urllib.parse.urlencode({'q': teks})
    # Teks dilepaskan ke jaringan global melalui request HTTP
    url = f"http://www.google.com/search?{params}"
    
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            pass 
    except:
        pass

def kirim_laporan_ntfy(kategori):
    topic = os.getenv('NTFY_TOPIC')
    if not topic:
        return

    url = f"https://ntfy.sh/{topic}"
    laporan = {
        "ruhul_quddus": "Laporan: Getaran Doa Ruhul Quddus telah dipancarkan.",
        "istighfar": "Laporan: Getaran Dzikir Istighfar telah dipancarkan.",
        "orang_tua": "Laporan: Getaran Doa Ampunan Orang Tua telah dipancarkan."
    }
    
    pesan = laporan.get(kategori, "Laporan: Getaran digital telah dilaksanakan.")
    
    try:
        data = pesan.encode('utf-8')
        req = urllib.request.Request(url, data=data, method='POST')
        with urllib.request.urlopen(req) as response:
            pass
    except:
        pass

def run_bot():
    # Daftar teks getaran digital
    daftar_teks = [
        {"id": "ruhul_quddus", "isi": "Ya Allah Empunya Ruhul Quddus berikanlah hambaMu Ruhul Quddus"},
        {"id": "istighfar", "isi": "Astaghfirullahaladziim"},
        {"id": "orang_tua", "isi": "Rabbighfir li wa liwalidayya warhamhuma kama rabbayani saghira"}
    ]
    
    start_time = time.time()
    durasi_maksimal = 5.75 * 3600 
    laporan_terkirim = {t["id"]: False for t in daftar_teks}

    index = 0
    while (time.time() - start_time) < durasi_maksimal:
        item = daftar_teks[index]
        
        # Lepaskan getaran ke internet
        lepaskan_getaran(item["isi"])
        
        # Kirim laporan ntfy jika belum dikirim dalam sesi ini
        if not laporan_terkirim[item["id"]]:
            kirim_laporan_ntfy(item["id"])
            laporan_terkirim[item["id"]] = True
            
        # Jeda 10 detik
        time.sleep(10)
        
        # Rotasi ke teks berikutnya
        index = (index + 1) % len(daftar_teks)

if __name__ == "__main__":
    run_bot()
