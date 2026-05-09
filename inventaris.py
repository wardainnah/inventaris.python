import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

def simpan_data():
    nama = entry_nama.get()
    jenis = combo_jenis.get()
    banyak = entry_banyak.get()
    satuan = entry_satuan.get()
    kondisi = var_kondisi.get()

    if not nama or not jenis or not banyak or not satuan or not kondisi:
        messagebox.showwarning("Peringatan", "Semua data harus diisi!")
        return

    messagebox.showinfo("Data Tersimpan",
        f"Nama Barang : {nama}\n"
        f"Jenis Barang : {jenis}\n"
        f"Banyak : {banyak} {satuan}\n"
        f"Kondisi : {kondisi}"
    )

def ulangi():
    entry_nama.delete(0, tk.END)
    combo_jenis.set("")
    entry_banyak.delete(0, tk.END)
    entry_satuan.delete(0, tk.END)
    var_kondisi.set(None)

def keluar():
    root.destroy()

# Window Utama
root = tk.Tk()
root.title("Input Inventaris Lab Komputer")
root.geometry("550x330")
root.configure(bg='lightblue')
root.resizable(False, False)

# Style untuk Combobox full kuning
style = ttk.Style()
style.theme_use('default')
style.configure("Yellow.TCombobox",
                fieldbackground="yellow",
                background="yellow",
                foreground="black")

# Frame utama
frame_utama = tk.Frame(root, bg="white", bd=3, relief=tk.SOLID)
frame_utama.place(x=20, y=20, width=510, height=290)

# Judul
judul = tk.Label(frame_utama, text="INPUT INVENTARIS LAB KOMPUTER",
                 font=("Arial", 12, "bold"), bg="lightgray", bd=2, relief=tk.SOLID)
judul.place(x=0, y=0, width=504, height=40)

# === NAMA BARANG ===
tk.Label(frame_utama, text="Nama Barang", font=("Arial", 10), bg="white").place(x=20, y=60)
frame_nama = tk.Frame(frame_utama, bg="black", padx=1, pady=1)
frame_nama.place(x=130, y=60, width=122, height=22)
entry_nama = tk.Entry(frame_nama, bg="yellow", font=("Arial", 10), bd=0)
entry_nama.pack(fill="both", expand=True)

# === JENIS BARANG ===
tk.Label(frame_utama, text="Jenis Barang", font=("Arial", 10), bg="white").place(x=270, y=60)
frame_jenis = tk.Frame(frame_utama, bg="black", padx=1, pady=1)
frame_jenis.place(x=370, y=60, width=122, height=22)
combo_jenis = ttk.Combobox(frame_jenis, font=("Arial", 10), state="readonly",
                           values=["Elektronik", "Non Elektronik"],
                           style="Yellow.TCombobox")
combo_jenis.pack(fill="both", expand=True)

# === BANYAK BARANG ===
tk.Label(frame_utama, text="Banyak Barang", font=("Arial", 10), bg="white").place(x=20, y=100)
frame_banyak = tk.Frame(frame_utama, bg="black", padx=1, pady=1)
frame_banyak.place(x=130, y=100, width=122, height=22)
entry_banyak = tk.Entry(frame_banyak, bg="yellow", font=("Arial", 10), bd=0)
entry_banyak.pack(fill="both", expand=True)

# === SATUAN ===
tk.Label(frame_utama, text="satuan", font=("Arial", 10), bg="white").place(x=270, y=100)
frame_satuan = tk.Frame(frame_utama, bg="black", padx=1, pady=1)
frame_satuan.place(x=370, y=100, width=122, height=22)
entry_satuan = tk.Entry(frame_satuan, bg="yellow", font=("Arial", 10), bd=0)
entry_satuan.pack(fill="both", expand=True)

# === KONDISI BARU/BEKAS ===
tk.Label(frame_utama, text="Kondisi baru/bekas", font=("Arial", 10), bg="white").place(x=20, y=140)
var_kondisi = tk.StringVar()
tk.Radiobutton(frame_utama, text="Baru", variable=var_kondisi, value="Baru", bg="white").place(x=170, y=140)
tk.Radiobutton(frame_utama, text="Bekas", variable=var_kondisi, value="Bekas", bg="white").place(x=170, y=165)

# === TOMBOL ===
tk.Button(frame_utama, text="Simpan", width=10, command=simpan_data, relief=tk.SOLID).place(x=100, y=220)
tk.Button(frame_utama, text="Ulangi", width=10, command=ulangi, relief=tk.SOLID).place(x=210, y=220)
tk.Button(frame_utama, text="Exit", width=10, command=keluar, relief=tk.SOLID).place(x=320, y=220)

root.mainloop()