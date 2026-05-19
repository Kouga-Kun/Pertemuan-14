import cv2
import numpy as np
import os
import random

# ==========================================
# 1. Konfigurasi Dataset
# ==========================================
DATASET_DIR = "dataset_bentuk"
CLASSES = ["lingkaran", "kotak", "segitiga"]
NUM_IMAGES_PER_CLASS = 100
IMG_SIZE = 128  # Resolusi gambar 128x128 piksel

# ==========================================
# 2. Persiapan Direktori
# ==========================================
# Membuat folder utama jika belum ada
if not os.path.exists(DATASET_DIR):
    os.makedirs(DATASET_DIR)

# Membuat sub-folder untuk masing-masing kelas
for cls in CLASSES:
    cls_dir = os.path.join(DATASET_DIR, cls)
    if not os.path.exists(cls_dir):
        os.makedirs(cls_dir)

# Fungsi untuk menghasilkan warna acak (B, G, R)
def get_random_color():
    return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

# ==========================================
# 3. Proses Generate Gambar
# ==========================================
print("Memulai pembuatan dataset...")

for cls in CLASSES:
    print(f"-> Membuat {NUM_IMAGES_PER_CLASS} gambar untuk kelas: {cls.upper()}...")
    
    for i in range(NUM_IMAGES_PER_CLASS):
        # Buat canvas kosong dengan latar belakang putih (255)
        img = np.ones((IMG_SIZE, IMG_SIZE, 3), dtype=np.uint8) * 255
        
        # Tentukan ukuran dan titik tengah bentuk secara acak
        color = get_random_color()
        size = random.randint(20, 45) # Ukuran bentuk acak
        # Memastikan bentuk tidak terpotong dengan memberi margin
        center_x = random.randint(size + 10, IMG_SIZE - size - 10)
        center_y = random.randint(size + 10, IMG_SIZE - size - 10)
        
        # Gambar bentuk berdasarkan kelas
        if cls == "lingkaran":
            cv2.circle(img, (center_x, center_y), size, color, -1)
            
        elif cls == "kotak":
            pt1 = (center_x - size, center_y - size)
            pt2 = (center_x + size, center_y + size)
            cv2.rectangle(img, pt1, pt2, color, -1)
            
        elif cls == "segitiga":
            # Menentukan 3 titik sudut segitiga
            pt1 = (center_x, center_y - size)
            pt2 = (center_x - size, center_y + size)
            pt3 = (center_x + size, center_y + size)
            pts = np.array([pt1, pt2, pt3], np.int32)
            pts = pts.reshape((-1, 1, 2))
            cv2.fillPoly(img, [pts], color)
            
        # Simpan gambar ke dalam folder kelas masing-masing
        # Format nama file: lingkaran_001.jpg
        file_name = f"{cls}_{i+1:03d}.jpg"
        file_path = os.path.join(DATASET_DIR, cls, file_name)
        cv2.imwrite(file_path, img)

print(f"\nSelesai! Dataset tersimpan di direktori: ./{DATASET_DIR}")