

import os
import shutil

# 1. Define folder paths
SOURCE_FOLDER = "source_images"
DESTINATION_FOLDER = "organized_images"


# 2. Find JPG and JPEG images
def find_jpg_files():

    image_files = []

    if not os.path.exists(SOURCE_FOLDER):
        print("Source folder does not exist!")
        return image_files

    for filename in os.listdir(SOURCE_FOLDER):

        file_path = os.path.join(SOURCE_FOLDER, filename)

        if os.path.isfile(file_path) and filename.lower().endswith((".jpg", ".jpeg")):
            image_files.append(filename)

    return image_files


# 3. Create destination folder
def create_destination_folder():

    if not os.path.exists(DESTINATION_FOLDER):
        os.makedirs(DESTINATION_FOLDER)
        print("\nDestination folder created successfully!")

    else:
        print("\nDestination folder already exists.")


# 4. Preview images
def preview_files(image_files):

    if not image_files:
        print("\nNo JPG or JPEG images found!")
        return False

    print("\n========== IMAGES FOUND ==========")

    for filename in image_files:
        print("->", filename)

    print("\nTotal images found:", len(image_files))

    return True


# 5. Generate unique file names
def get_unique_path(filename):

    destination_path = os.path.join(
        DESTINATION_FOLDER, filename
    )

    if not os.path.exists(destination_path):
        return destination_path

    name, extension = os.path.splitext(filename)
    counter = 1

    while True:

        new_filename = f"{name}_{counter}{extension}"

        new_path = os.path.join(
            DESTINATION_FOLDER, new_filename
        )

        if not os.path.exists(new_path):
            return new_path

        counter += 1


# 6. Move images safely
def move_images(image_files):

    create_destination_folder()

    moved_count = 0
    failed_count = 0

    print("\n========== MOVING IMAGES ==========")

    for filename in image_files:

        source_path = os.path.join(
            SOURCE_FOLDER, filename
        )

        destination_path = get_unique_path(filename)

        try:
            shutil.move(source_path, destination_path)

            print("Moved successfully:", filename)
            moved_count += 1

        except OSError as error:
            print("Could not move:", filename)
            print("Reason:", error)
            failed_count += 1

    print("\n========== FINAL REPORT ==========")
    print("Successfully moved:", moved_count)
    print("Failed to move:", failed_count)
    print("Destination folder:", DESTINATION_FOLDER)


# 7. Main program
def main():

    print("===================================")
    print("       SMART JPG FILE ORGANIZER")
    print("===================================")

    if not os.path.isdir(SOURCE_FOLDER):
        print("\nSource folder not found!")
        return

    image_files = find_jpg_files()

    if not preview_files(image_files):
        return

    choice = input(
        "\nDo you want to move these images? (yes/no): "
    ).strip().lower()

    if choice == "yes":
        move_images(image_files)

    else:
        print("\nOperation cancelled. No images were moved.")


# 8. Run the program
if __name__ == "__main__":
    main()
