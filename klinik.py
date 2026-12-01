import sqlite3
import tkinter as tk
from tkinter import messagebox



def create_db():
    conn = sqlite3.connect("Klinik.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            nim INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_mahasiswa TEXT NOT NULL,
            semester INTEGER NOT NULL,
            jam_tidur INTEGER NOT NULL,
            tingkat_stress INTEGER NOT NULL,
            nilai_prediksi INTEGER,
            hasil_prediksi TEXT
        )
    """)

    conn.commit()
    conn.close()


create_db()



def prediksi_stress(tingkat_stress):

    if tingkat_stress >= 8:
        return "Risiko Tinggi", "#ff0000"

    elif 5 <= tingkat_stress <= 7:
        return "Risiko Sedang", "#ffee00"

    elif 1 <= tingkat_stress <= 4:
            return "Risiko Rendah", "#7bff00"
    
    else:
        return "Tidak Dapat Ditentukan", "#ffffff"



def submit_nilai():

    nama = entry_nama.get().strip()
    nim = entry_nim.get().strip()
    semester = entry_semester.get().strip()

    try:
        semester = int(entry_semester.get())
        stress = int(entry_stress.get())

    except ValueError:
        messagebox.showerror("Error", "Input harus berupa angka!")
        return

    if not nama:
        messagebox.showerror("Error", "Nama mahasiswa tidak boleh kosong!")
        return

    if not nim:
        messagebox.showerror("Error", "nim tidak boleh kosong!")
        return

    if not semester:
        messagebox.showerror("Error", "semester keanggotaan harus diisi!")
        return

    if semester < 0 or stress < 0:
        messagebox.showerror("Error", "Angka tidak boleh negatif!")
        return

    hasil_prediksi, warna = prediksi_stress(
        stress
    )

    conn = sqlite3.connect("Klinik.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO nilai_siswa (
            nim INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_mahasiswa TEXT NOT NULL,
            semester TEXT NOT NULL,
            jam_tidur INTEGER NOT NULL,
            tingkat_stress INTEGER NOT NULL,
            nilai_prediksi INTEGER,
            hasil_prediksi TEXT
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        nim,
        nama,
        semester,
        stress,
        stress,
        hasil_prediksi
    ))

    conn.commit()
    conn.close()

    messagebox.showinfo(
        "Hasil Prediksi",
        f"Nama Mahasiswa: {nama}\n"
        f"nim :{nim}\n"
        f"Hasil Prediksi: {hasil_prediksi}"
    )

    entry_nama.delete(0, tk.END)
    entry_nim.delete(0, tk.END)
    entry_semester.delete(0, tk.END)
    entry_stress.delete(0, tk.END)




root = tk.Tk()
root.title("klinik by russ.co")
root.geometry("450x500")


label_judul = tk.Label(
    root,
    text="Cek Kondisi Mental",
    font=("Arial", 18, "bold")
)
label_judul.pack(pady=10)


def buat_input(teks):

    frame = tk.Frame(root)
    frame.pack(pady=5)

    tk.Label(
        frame,
        text=teks,
        width=22,
        anchor="w"
    ).pack(side="left")

    entry = tk.Entry(frame, width=20)
    entry.pack(side="left")
    return entry

entry_nama = buat_input("Nama Mahasiswa")
entry_nim = buat_input("nim Mahasiswa")
entry_semester = buat_input("semester ")
entry_stress = buat_input("Tingkat Kestressan")



def on_enter(e):
    btn_submit["bg"] = "#50fa7b"
    btn_submit["fg"] = "black"


def on_leave(e):
    btn_submit["bg"] = "SystemButtonFace"
    btn_submit["fg"] = "black"


btn_submit = tk.Button(
    root,
    text="Submit",
    command=submit_nilai
)

btn_submit.pack(pady=15)
btn_submit.bind("<Enter>", on_enter)
btn_submit.bind("<Leave>", on_leave)

root.mainloop()