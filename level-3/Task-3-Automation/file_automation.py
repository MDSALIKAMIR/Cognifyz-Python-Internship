import os
import shutil

# Folder categories and their file extensions
EXTENSIONS_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".flac"],
    "Text": [".txt", ".md", ".log"],
    "Archives": [".zip", ".tar", ".gz", ".7z"]
}


def organize_files(folder_path):

    if not os.path.exists(folder_path):
        print("Folder does not exist.")
        return

    files = os.listdir(folder_path)

    for filename in files:

        source_path = os.path.join(folder_path, filename)

        # Skip folders
        if os.path.isdir(source_path):
            continue

        extension = os.path.splitext(filename)[1].lower()

        destination_folder = "Others"

        # Find correct category
        for category, extensions in EXTENSIONS_MAP.items():
            if extension in extensions:
                destination_folder = category
                break

        # Create destination folder
        destination_path = os.path.join(
            folder_path,
            destination_folder
        )

        os.makedirs(destination_path, exist_ok=True)

        # Move file
        shutil.move(
            source_path,
            os.path.join(destination_path, filename)
        )

        print(f"Moved: {filename} → {destination_folder}/")

    print("\nFile organization completed successfully!")


if __name__ == "__main__":

    folder = "./sample_folder"

    organize_files(folder)