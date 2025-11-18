import tkinter as tk
import tkinter.messagebox
import sqlite3

def inisialisasi_database():
    """Membuat koneksi database dan tabel jika belum ada"""
    conn = sqlite3.connect('nilai_siswa.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_siswa TEXT NOT NULL,
            biologi REAL NOT NULL,
            fisika REAL NOT NULL,
            inggris REAL NOT NULL,
            prediksi_fakultas TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def prediksi_fakultas(nilai_biologi, nilai_fisika, nilai_inggris):
    """Fungsi untuk memprediksi fakultas berdasarkan nilai tertinggi"""
    if nilai_biologi > nilai_fisika and nilai_biologi > nilai_inggris:
        return "Kedokteran"
    elif nilai_fisika > nilai_biologi and nilai_fisika > nilai_inggris:
        return "Teknik"
    elif nilai_inggris > nilai_biologi and nilai_inggris > nilai_fisika:
        return "Bahasa"
    else:
        if nilai_biologi >= nilai_fisika and nilai_biologi >= nilai_inggris:
            return "Kedokteran"
        elif nilai_fisika >= nilai_inggris:
            return "Teknik"
        else:
            return "Bahasa"

def submit_nilai():
    """Fungsi untuk menangani submit nilai"""
    nama = entry_nama.get()
    try:
        biologi = float(entry_biologi.get())
        fisika = float(entry_fisika.get())
        inggris = float(entry_inggris.get())
    except ValueError:
        tkinter.messagebox.showerror("Error", "Masukkan nilai yang valid untuk semua mata pelajaran!")
        return
    
    #Validasi nilai (0-100)
    if not (0 <= biologi <= 100 and 0 <= fisika <= 100 and 0 <= inggris <= 100):
        tkinter.messagebox.showerror("Error", "Nilai harus antara 0 dan 100!")
        return
    
    fakultas = prediksi_fakultas(biologi, fisika, inggris)
    
    conn = sqlite3.connect('nilai_siswa.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
        VALUES (?, ?, ?, ?, ?)
    ''', (nama, biologi, fisika, inggris, fakultas))
    conn.commit()
    conn.close()
    
    hasil_text = f"Hasil Prediksi: {fakultas}\n\nDetail Nilai:\n"
    hasil_text += f"Biologi: {biologi}\n"
    hasil_text += f"Fisika: {fisika}\n"
    hasil_text += f"Inggris: {inggris}\n"
    hasil_text += f"Fakultas Terpilih: {fakultas}"
    
    output_label.config(text=hasil_text)
    tkinter.messagebox.showinfo("Hasil Prediksi", f"Fakultas: {fakultas}\n\nData berhasil disimpan ke database!")

inisialisasi_database()

#Membuat GUI
top = tk.Tk()
top.title("Aplikasi Prediksi Fakultas")
top.geometry("500x400")

judul = tk.Label(top, text="Aplikasi Prediksi Fakultas", 
                font=("Arial", 16, "bold"), relief=tk.RAISED)
judul.pack(padx=10, pady=15)

#Frame input data
input_frame = tk.Frame(top)
input_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)

frame_nama = tk.Frame(input_frame)
frame_nama.pack(fill=tk.X, pady=5)
label_nama = tk.Label(frame_nama, text="Nama Siswa:", width=15, anchor='w')
label_nama.pack(side=tk.LEFT)
entry_nama = tk.Entry(frame_nama, bd=2, relief=tk.SUNKEN)
entry_nama.pack(side=tk.RIGHT, fill=tk.X, expand=True)

frame_biologi = tk.Frame(input_frame)
frame_biologi.pack(fill=tk.X, pady=5)
label_biologi = tk.Label(frame_biologi, text="Nilai Biologi:", width=15, anchor='w')
label_biologi.pack(side=tk.LEFT)
entry_biologi = tk.Entry(frame_biologi, bd=2, relief=tk.SUNKEN)
entry_biologi.pack(side=tk.RIGHT, fill=tk.X, expand=True)

frame_fisika = tk.Frame(input_frame)
frame_fisika.pack(fill=tk.X, pady=5)
label_fisika = tk.Label(frame_fisika, text="Nilai Fisika:", width=15, anchor='w')
label_fisika.pack(side=tk.LEFT)
entry_fisika = tk.Entry(frame_fisika, bd=2, relief=tk.SUNKEN)
entry_fisika.pack(side=tk.RIGHT, fill=tk.X, expand=True)

frame_inggris = tk.Frame(input_frame)
frame_inggris.pack(fill=tk.X, pady=5)
label_inggris = tk.Label(frame_inggris, text="Nilai Inggris:", width=15, anchor='w')
label_inggris.pack(side=tk.LEFT)
entry_inggris = tk.Entry(frame_inggris, bd=2, relief=tk.SUNKEN)
entry_inggris.pack(side=tk.RIGHT, fill=tk.X, expand=True)

submit_button = tk.Button(top, text="Submit Nilai", 
                         command=submit_nilai, 
                         bg="lightblue", 
                         font=("Arial", 12, "bold"))
submit_button.pack(padx=10, pady=20)

output_label = tk.Label(top, text="Hasil Prediksi: -", 
                       justify=tk.LEFT, 
                       bg="lightyellow",
                       relief=tk.SUNKEN,
                       padx=10,
                       pady=10)
output_label.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

info_label = tk.Label(top, 
                     text="Keterangan:\n- Biologi tertinggi → Kedokteran\n- Fisika tertinggi → Teknik\n- Inggris tertinggi → Bahasa",
                     font=("Arial", 9),
                     fg="gray")
info_label.pack(padx=10, pady=5)

top.mainloop()