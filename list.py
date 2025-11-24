import os
import pandas as pd

# 🔧 EDIT THIS FOLDER PATH
INPUT_DIR = r"/media/heritage-foundation/Seagate Hub/HF_saurabhj_backup_whole/Office/Extracted_OCR/September_2025"
OUTPUT_EXCEL = r"/home/heritage-foundation/Office/excel/September_2025.xlsx"

def main():
    if not os.path.isdir(INPUT_DIR):
        print(f"❌ Folder not found: {INPUT_DIR}")
        return
    
    file_names = [
        f.name for f in os.scandir(INPUT_DIR)
        if f.is_file() and f.name.lower().endswith(".txt")
    ]

    if not file_names:
        print("⚠️ No .txt files found in the folder!")
        return

    df = pd.DataFrame({"file_name": file_names})
    df.to_excel(OUTPUT_EXCEL, index=False)

    print(f"✅ Excel successfully created with {len(file_names)} files!")
    print(f"📁 Saved to: {OUTPUT_EXCEL}")

if __name__ == "__main__":
    main()
