"""
File Organizer Script
- Scans a folder and moves files into subfolders by extension
- Uses os, shutil
- Handles filename collisions (auto-renames instead of overwriting)
- Dry-run mode + logging
"""

import os
import shutil
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')


def get_unique_destination(dest_folder, filename):
    """Return a destination path that won't overwrite an existing file.
    If 'file.txt' exists, tries 'file_1.txt', 'file_2.txt', etc."""
    dest_path = os.path.join(dest_folder, filename)

    if not os.path.exists(dest_path):
        return dest_path

    name, ext = os.path.splitext(filename)
    counter = 1
    while True:
        new_name = f"{name}_{counter}{ext}"
        new_path = os.path.join(dest_folder, new_name)
        if not os.path.exists(new_path):
            return new_path
        counter += 1


def organize_files(directory_path, dry_run=False):
    if not os.path.exists(directory_path):
        logging.error("Directory not found.")
        return

    for filename in os.listdir(directory_path):
        file_path = os.path.join(directory_path, filename)

        # Skip directories
        if os.path.isdir(file_path):
            continue

        # Get extension and define destination folder
        _, ext = os.path.splitext(filename)
        ext = ext.lstrip('.').lower() or "no_extension"
        dest_folder = os.path.join(directory_path, ext.upper() + "_Files")

        # Resolve collisions before deciding the final destination path
        dest_path = get_unique_destination(dest_folder, filename)
        final_name = os.path.basename(dest_path)

        if dry_run:
            if final_name != filename:
                logging.info(f"[DRY RUN] Would move '{filename}' to '{dest_folder}' as '{final_name}' (renamed to avoid collision)")
            else:
                logging.info(f"[DRY RUN] Would move '{filename}' to '{dest_folder}'")
        else:
            if not os.path.exists(dest_folder):
                os.makedirs(dest_folder)

            try:
                shutil.move(file_path, dest_path)
                if final_name != filename:
                    logging.info(f"Moved '{filename}' -> '{dest_folder}' as '{final_name}' (renamed to avoid collision)")
                else:
                    logging.info(f"Moved '{filename}' -> '{dest_folder}'")
            except Exception as e:
                logging.error(f"Error moving '{filename}': {e}")


# ---------- Example usage ----------
if __name__ == "__main__":
    target_dir = "./test_folder"

    # Step 1: dry run to preview what would happen
    logging.info("--- DRY RUN ---")
    organize_files(target_dir, dry_run=True)

    # Step 2: uncomment to actually perform the move
    # logging.info("--- LIVE RUN ---")
    # organize_files(target_dir, dry_run=False)