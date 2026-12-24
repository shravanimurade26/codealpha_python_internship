from pathlib import Path
import shutil


def move_jpg_files(source_dir: str, dest_dir: str) -> None:
    src = Path(source_dir)
    dst = Path(dest_dir)

    if not src.exists() or not src.is_dir():
        print(f"Source folder does not exist: {src}")
        return

    dst.mkdir(parents=True, exist_ok=True)
    moved_count = 0

    for item in src.iterdir():
        if item.is_file() and item.suffix.lower() == ".jpg":
            target = dst / item.name
            shutil.move(str(item), str(target))
            print(f"Moved: {item.name} -> {target}")
            moved_count += 1

    print(f"\nDone. Total .jpg files moved: {moved_count}")


if __name__ == "__main__":
    source_folder = input("Enter source folder path: ").strip()
    destination_folder = input("Enter destination folder path: ").strip()
    move_jpg_files(source_folder, destination_folder)