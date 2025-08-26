import os
import shutil

CATEGORY_FOLDERS = [
    "Documents", "Video", "Audio", "Images",
    "Zip Files", "Code", "Other", "Folders"
]

def undo_sort(path):
    path = os.path.abspath(path)
    print(f"\n🔁 Undoing sort in: {path}")

    for folder in CATEGORY_FOLDERS:
        folder_path = os.path.join(path, folder)
        if os.path.exists(folder_path):
            for item in os.listdir(folder_path):
                item_path = os.path.join(folder_path, item)
                target_path = os.path.join(path, item)

                if os.path.exists(target_path):
                    print(f"⚠️ Skipping {item}: already exists in main folder.")
                    continue

                try:
                    shutil.move(item_path, path)
                except Exception as e:
                    print(f"❌ Error moving {item}: {e}")

            try:
                os.rmdir(folder_path)
            except OSError:
                print(f"📁 Couldn't delete folder (not empty?): {folder_path}")

    print("\n✅ Undo complete!")

if __name__ == "__main__":
    user_path = input("📁 Enter the path of the folder where sorting was done:\n> ").strip()
    undo_sort(user_path)
