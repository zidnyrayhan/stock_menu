import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

# Koneksi ke database
db = mysql.connector.connect(
    host="localhost",
    user="root",       
    password="Bl00M2201",      
    database="zidny_stock"
)
cursor = db.cursor()

#  Fitur Read Table 
def read_table():
    cursor.execute("SELECT * FROM barang")
    result = cursor.fetchall()
    print("\n=== Data Barang ===")
    print("ID | Kode | Nama Barang | Kategori | Stok")
    print("-"*60)
    for row in result:
        print(row)

#  Fitur Show Statistik 
def show_statistik():
    df = pd.read_sql("SELECT * FROM barang", db)
    print("\n=== Statistik Deskriptif Stok ===")
    print(f"Min stok   : {df['stok'].min()}")
    print(f"Max stok   : {df['stok'].max()}")
    print(f"Average    : {df['stok'].mean():.2f}")
    print(f"Mean       : {df['stok'].mean():.2f}")

#  Fitur Add Data 
def add_data():
    kode = input("Input Code barang: ")
    nama = input("Input Name barang: ")
    kategori = input("Input Category barang: ")
    stok = int(input("Input Stock:  "))

    sql = "INSERT INTO barang (kode_barang, nama_barang, kategori, stok) VALUES (%s, %s, %s, %s)"
    val = (kode, nama, kategori, stok)
    cursor.execute(sql, val)
    db.commit()
    print("Data berhasil ditambahkan!")

# Fitur Data Visualization 
def data_visualization():
    df = pd.read_sql("SELECT * FROM barang", db)

    print("\n=== Pilihan Visualisasi ===")
    print("1. Pie Chart kategori")
    print("2. Histogram stok")
    print("3. Bar Chart stok per barang")
    pilih = input("Pilih jenis visualisasi: ")

    if pilih == "1":
        df['kategori'].value_counts().plot.pie(autopct='%1.1f%%', figsize=(6,6))
        plt.title("Distribusi Kategori Barang")
        plt.ylabel("")
        plt.show()

    elif pilih == "2":
        df['stok'].plot.hist(bins=10, edgecolor="black")
        plt.title("Distribusi Stok Barang")
        plt.xlabel("Jumlah Stok")
        plt.ylabel("Frekuensi")
        plt.show()

    elif pilih == "3":
        plt.figure(figsize=(10,6))
        plt.bar(df['nama_barang'], df['stok'])
        plt.xticks(rotation=45)
        plt.title("Stok per Barang")
        plt.xlabel("Nama Barang")
        plt.ylabel("Jumlah Stok")
        plt.tight_layout()
        plt.show()

    else:
        print("Pilihan tidak valid!")

#  Menu Utama 
def menu():
    while True:
        print("\n=== Stock Menu  ===")
        print("1. Read Table")
        print("2. Show Statistik")
        print("3. Add Data")
        print("4. Data Visualization")
        print("5. Exit")
        pilihan = input("Input menu: ")

        if pilihan == "1":
            read_table()
        elif pilihan == "2":
            show_statistik()
        elif pilihan == "3":
            add_data()
        elif pilihan == "4":
            data_visualization()
        elif pilihan == "5":
            print("Exit from program.")
            break
        else:
            print("Not valid!")

if __name__ == "__main__":
    menu()

