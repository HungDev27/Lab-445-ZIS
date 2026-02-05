import os
import time
import csv
import shutil

INPUT_DIR = "/app/input"
PROCESSED_DIR = "/app/processed"
ERROR_DIR = "/app/error"

def process_file(filepath):
    filename = os.path.basename(filepath)
    print(f"Processing file: {filename}")

    had_error = False  # chỉ để thống kê, không dùng để chuyển sang error

    try:
        with open(filepath, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    sku = row["sku"]
                    qty = int(row["qty"])

                    if qty < 0:
                        raise ValueError("Quantity cannot be negative")

                    print(f"✅ Updated: SKU={sku}, qty={qty}")

                except Exception as e:
                    had_error = True
                    print(f"⚠️ Skipped bad row: {row} | Reason: {e}")

        # ✅ Dù có dòng lỗi, vẫn chuyển file sang processed
        shutil.move(filepath, os.path.join(PROCESSED_DIR, filename))
        print(f"📦 Moved file to processed: {filename}")

    except Exception as e:
        # ❌ Chỉ khi file lỗi nặng (không mở được, sai format...) mới chuyển vào error
        print(f"❌ File processing failed: {e}")
        shutil.move(filepath, os.path.join(ERROR_DIR, filename))
        print(f"🗑️ Moved file to error: {filename}")

def start_watching():
    print("Watcher started...")

    while True:
        files = os.listdir(INPUT_DIR)

        for f in files:
            if f.endswith(".csv"):
                filepath = os.path.join(INPUT_DIR, f)
                process_file(filepath)

        time.sleep(5)

if __name__ == "__main__":
    start_watching()
