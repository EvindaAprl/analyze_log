# Contoh log sederhana untuk dianalisis
log = [
    "2026-06-01 10:00:01 INFO User login from 192.168.201.10",
    "2026-06-01 10:01:15 ERROR Failed login from 192.168.201.11",
    "2026-06-01 10:02:30 ERROR Failed login from 192.168.201.11",
    "2026-06-01 10:03:45 INFO User logout from 192.168.201.10",
    "2026-06-01 10:04:20 ERROR Failed login from 192.168.201.12",
    "2026-06-01 10:05:00 ERROR Failed login from 192.168.201.11",
    "2026-06-01 10:06:10 WARNING Disk usage high",
    "2026-06-01 10:07:50 ERROR Failed login from 192.168.201.13",
    "2026-06-01 10:08:20 ERROR Failed login from 192.168.201.13",
]

# Tampilkan semua baris error
def get_show_error(log):
    teks = "=== DAFTAR BARIS ERROR ===\n"
    for i in log:
        if "ERROR" in i:
            teks += i + "\n"
    return teks

# Hitung jumlah error per IP
def count_error(log):
    error_per_ip = {}
    for i in log:
        if "ERROR" in i:
            ip = i.split()[-1]
            if ip in error_per_ip:
                error_per_ip[ip] += 1
            else:
                error_per_ip[ip] = 1
    return error_per_ip

# Ubah data Dict menjadi format teks laporan
def get_count_error_text(error_per_ip):
    teks = "\n=== JUMLAH ERROR PER IP ===\n"
    for key, value in error_per_ip.items():
        teks += f"{key} = {value} kali\n"
    return teks

# Tentukan IP paling mencurigakan
def get_detect_ip(error_per_ip):
    ip_mencurigakan = max(error_per_ip, key=error_per_ip.get)
    jumlah_error = error_per_ip[ip_mencurigakan]
    teks = "\n=== IP PALING MENCURIGAKAN ===\n"
    teks += f"IP: {ip_mencurigakan} (Total Error: {jumlah_error})\n"
    return teks
    
# Simpan hasil ke file report.txt
def save_file(log):
    data_dict = count_error(log)
    
    bagian_1 = get_show_error(log)
    bagian_2 = get_count_error_text(data_dict)
    bagian_3 = get_detect_ip(data_dict)
    
    laporan_lengkap = bagian_1 + bagian_2 + bagian_3
    
    # Tampilkan laporan lengkap di console
    print(laporan_lengkap)
    
    # Tulis hasil ke dalam file report.txt
    with open("report.txt", "w") as file:
        file.write(laporan_lengkap)
        
    print("Laporan sukses dibuat dan disimpan ke 'report.txt'!")

# Panggil fungsi untuk menjalankan seluruh proses
save_file(log)
