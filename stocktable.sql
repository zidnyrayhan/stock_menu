CREATE DATABASE zidny_stock;
USE zidny_stock;

CREATE TABLE barang (
    id_barang INT AUTO_INCREMENT PRIMARY KEY,   -- ID unik auto
    kode_barang VARCHAR(15) NOT NULL UNIQUE,    -- Kode barang harus unik
    nama_barang VARCHAR(25) NOT NULL,          -- Nama barang
    kategori VARCHAR(25) NOT NULL,              -- Kategori barang
    stok INT NOT NULL DEFAULT 0                 -- Jumlah stok
);

INSERT INTO barang (kode_barang, nama_barang, kategori, stok) VALUES
('WE001', 'Komputer', 'Elektronik', 5),
('WE002', 'Smartphone', 'Elektronik', 10),
('WE003', 'Television', 'Elektronik', 10),

('AS001', 'Kemeja', 'Pakaian', 20),
('AS002', 'Celana Jeans', 'Pakaian', 30),
('AS003', 'Jaket', 'Pakaian', 10),

('FG001', 'Daging', 'Makanan', 70),
('FG002', 'Nasi', 'Makanan', 50),
('FG003', 'Bakso', 'Makanan', 40),

('TY001', 'Sapu', 'Rumah Tangga', 70),
('TY002', 'Gelas', 'Rumah Tangga', 60),
('TY003', 'Panci', 'Rumah Tangga', 15),

('CV001', 'Maskara', 'Kosmetik', 55),
('CV002', 'Bedak', 'Kosmetik', 30),
('CV003', 'Parfum', 'Kosmetik', 10);

SELECT * FROM barang;











