# Gunakan image Python yang ringan
FROM python:3.9-slim

# Atur direktori kerja
WORKDIR /app

# Copy semua file ke dalam container
COPY . .

# Instal semua library yang dibutuhkan
RUN pip install --no-cache-dir -r requirements.txt

# Buka port 7860 (Hugging Face Spaces mewajibkan aplikasi jalan di port ini)
EXPOSE 7860

# Jalankan Flask menggunakan Gunicorn
CMD ["gunicorn", "-b", "0.0.0.0:7860", "app:app"]