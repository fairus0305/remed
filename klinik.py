import sqlite3
import tkinter as tk
from tkinter import messagebox


def create_db():
    conn = sqlite3.connect("Klinik.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            nim TEXT PRIMARY KEY,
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

    try:
        semester = int(entry_semester.get())
        tidur = int(entry_tidur.get())
        stress = int(entry_stress.get())

    except ValueError:
        messagebox.showerror("Error", "Input harus berupa angka!")
        return

    if not nama:
        messagebox.showerror("Error", "Nama mahasiswa tidak boleh kosong!")
        return

    if not nim:
        messagebox.showerror("Error", "NIM tidak boleh kosong!")
        return

    if semester <= 0:
        messagebox.showerror("Error", "Semester harus lebih dari 0")
        return

    if stress < 1 or stress > 10:
        messagebox.showerror("Error", "Tingkat stres harus antara 1-10!")
        return

    hasil_prediksi, warna = prediksi_stress(stress)

    conn = sqlite3.connect("Klinik.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO nilai_siswa (
                nim,
                nama_mahasiswa,
                semester,
                jam_tidur,
                tingkat_stress,
                nilai_prediksi,
                hasil_prediksi
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            nim,
            nama,
            semester,
            tidur,
            stress,
            stress,
            hasil_prediksi
        ))

        conn.commit()

    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "NIM sudah terdaftar!")
        conn.close()
        return

    conn.close()

    messagebox.showinfo(
        "Hasil Prediksi",
        f"Nama Mahasiswa: {nama}\n"
        f"NIM: {nim}\n"
        f"Hasil Prediksi: {hasil_prediksi}"
    )

    entry_nama.delete(0, tk.END)
    entry_nim.delete(0, tk.END)
    entry_semester.delete(0, tk.END)
    entry_tidur.delete(0, tk.END)
    entry_stress.delete(0, tk.END)


root = tk.Tk()
root.title("Klinik by russ.co")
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
entry_nim = buat_input("NIM Mahasiswa")
entry_semester = buat_input("Semester")
entry_tidur = buat_input("Jam Tidur")
entry_stress = buat_input("Tingkat Stres (1-10)")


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
