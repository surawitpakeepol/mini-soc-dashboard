
from pathlib import Path
import gzip

# ตำแหน่งโฟลเดอร์ Dataset
DATA_DIR = Path("data/raw")

files = ["auth.txt.gz", "redteam.txt.gz"]

for filename in files:
    file_path = DATA_DIR / filename

    print(f"\n{'=' * 50}")
    print(f"File: {filename}")

    if not file_path.exists():
        print("ERROR: File not found!")
        continue

    # แสดงขนาดไฟล์ที่บีบอัด
    size_mb = file_path.stat().st_size / (1024 * 1024)
    print(f"Compressed size: {size_mb:.2f} MB")

    # อ่านเฉพาะ 5 บรรทัดแรก ไม่อ่านทั้งไฟล์
    try:
        with gzip.open(
            file_path, "rt", encoding="utf-8", errors="replace"
        ) as file:
            print("\nFirst 5 lines:")

            for i in range(5):
                line = file.readline()

                if not line:
                    break

                print(line.rstrip())

    except Exception as error:
        print(f"ERROR: {error}")
