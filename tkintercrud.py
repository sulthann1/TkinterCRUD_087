import sqlite3
import tkinter as tk
from tkinter import messagebox


def buat_database():
    conn = sqlite3.connect('sekolah.db')
    cursor = conn.cursor()
   
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_siswa TEXT,
            biologi INTEGER,
            fisika INTEGER,
            inggris INTEGER,
            prediksi_fakultas TEXT
        )
    ''')
    conn.commit()
    conn.close()

def simpan_ke_db(nama, bio, fis, ing, prediksi):
    """Menyimpan data ke SQLite"""
    conn = sqlite3.connect('sekolah.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas)
        VALUES (?, ?, ?, ?, ?)
    ''', (nama, bio, fis, ing, prediksi))
    conn.commit()
    conn.close()


def tentukan_prediksi(bio, fis, ing):
    """Menentukan fakultas berdasarkan nilai tertinggi"""
    
    if bio > fis and bio > ing:
        return "Kedokteran"
    elif fis > bio and fis > ing:
        return "Teknik"
    elif ing > bio and ing > fis:
        return "Bahasa"
    else:
        return "Tidak Diketahui (Nilai Kembar)"



def submit_nilai():
    try:
        nama = entry_nama.get()
        bio = int(entry_biologi.get())
        fis = int(entry_fisika.get())
        ing = int(entry_inggris.get())

        if not nama:
            messagebox.showwarning("Peringatan", "Nama siswa tidak boleh kosong!")
            return

        hasil_prediksi = tentukan_prediksi(bio, fis, ing)

        simpan_ke_db(nama, bio, fis, ing, hasil_prediksi)

        messagebox.showinfo("Sukses", f"Data berhasil disimpan!\nPrediksi Fakultas: {hasil_prediksi}")
        
        entry_nama.delete(0, tk.END)
        entry_biologi.delete(0, tk.END)
        entry_fisika.delete(0, tk.END)
        entry_inggris.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Pastikan nilai Biologi, Fisika, dan Inggris berupa angka!")


buat_database() 

root = tk.Tk()
root.title("Prediksi Fakultas Siswa")
root.geometry("400x400")
root.configure(bg="#88e5da")


label_judul = tk.Label(root, text="Input Nilai Siswa", font=("Arial", 14, "bold"))
label_judul.pack(pady=10)


tk.Label(root, text="Nama Siswa:").pack()
entry_nama = tk.Entry(root)
entry_nama.pack(pady=5)


tk.Label(root, text="Nilai Biologi:").pack()
entry_biologi = tk.Entry(root)
entry_biologi.pack(pady=5)


tk.Label(root, text="Nilai Fisika:").pack()
entry_fisika = tk.Entry(root)
entry_fisika.pack(pady=5)


tk.Label(root, text="Nilai Bahasa Inggris:").pack()
entry_inggris = tk.Entry(root)
entry_inggris.pack(pady=5)


btn_submit = tk.Button(root, text="Submit Nilai", command=submit_nilai, bg="lightblue")
btn_submit.pack(pady=20)


root.mainloop()