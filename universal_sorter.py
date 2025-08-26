import shutil
import os

EXTENSIONS = {
    "Documents": ["doc", "docx", "txt", "pdf"],
    "Video": ["mkv", "mp4", "webm", "mov", "avi", "m4v"],
    "Audio": ["mp3", "wav", "flac"],
    "Images": ["psd", "jpg", "png", "tiff", "bmp"],
    "Zip Files": ["zip", " "rar", "7z", "iso"],
    "Code": ["html", "css", "py", "js", "php", "rb", "xml",
             "json", "pyw", "c", "sh", "bat", "cs", "java"],
    "Folders": [],
    "Other": []
}

SKIP_FOLDERS = ['System Volume Information', '$Recycle.Bin']

def sort_files(path):
    path = os.path.abspath(path)
    if not os.path.exists(path):
        print("❌ Provided path does not exist.")
        return

    print(f"\n📂 Sorting files in: {path}")
    files = os.listdir(path)
    dont_touch = list(EXTENSIONS.keys())

    for folder in EXTENSIONS:
        os.makedirs(os.path.join(path, folder), exist_ok=True)

    for file in files:
        full_path = os.path.join(path, file)

        if file.startswith('$') or file.startswith('.') or file in SKIP_FOLDERS:
            print(f"⏭️ Skipping system/hidden: {file}")
            continue

        try:
            if os.path.isdir(full_path):
                if file not in dont_touch:
                    shutil.move(full_path, os.path.join(path, "Folders"))
                continue

            ext = os.path.splitext(file)[1][1:].lower()
            moved = False

            for folder, exts in EXTENSIONS.items():
                if ext in exts:
                    shutil.move(full_path, os.path.join(path, folder))
                    moved = True
                    break

            if not moved:
                shutil.move(full_path, os.path.join(path, "Other"))

        except Exception as e:
            print(f"⚠️ Error moving {file}: {e}")

    print("\n✅ Sorting complete!")

if __name__ == "__main__":
    user_path = input("📁 Enter the full path of the folder you want to sort:\n> ").strip()
    sort_files(user_path)
