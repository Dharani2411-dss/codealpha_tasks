
# Smart JPG File Organizer

## CodeAlpha Python Programming Internship – Task 3

### Project Description
Smart JPG File Organizer is a Python-based file automation tool that automatically identifies and moves JPG and JPEG images from a source folder into a separate destination folder.

It helps organize image files efficiently while avoiding accidental file overwrites.

### Features
- Identifies both JPG and JPEG images.
- Displays the list of images before moving.
- Asks for user confirmation.
- Automatically creates the destination folder if it does not exist.
- Moves images using Python's shutil module.
- Prevents duplicate filenames from overwriting existing files.
- Displays a final report of successful and failed operations.
- Handles file-related errors.

### Technologies Used
- Python 3
- os module
- shutil module

### Project Structure

```text
CodeAlpha_TaskAutomation/
│
├── jpg_organizer.py
├── README.md
│
├── source_images/
│
└── organized_images/
```

### How to Run

1. Install Python 3 on your computer.
2. Download or clone this repository.
3. Place JPG or JPEG images inside the `source_images` folder.
4. Open the project folder in VS Code.
5. Run the following command:

```bash
python jpg_organizer.py
```

6. Review the images displayed by the program.
7. Type `yes` to move the images or `no` to cancel.

### Sample Output

```text
SMART JPG FILE ORGANIZER

========== IMAGES FOUND ==========
-> dress.jpg
-> polam.jpg
-> tomato.jpeg

Total images found: 3

========== MOVING IMAGES ==========
Moved successfully: dress.jpg
Moved successfully: polam.jpg
Moved successfully: tomato.jpeg

========== FINAL REPORT ==========
Successfully moved: 3
Failed to move: 0
Destination folder: organized_images
```

### Learning Outcomes
- Python file handling
- Working with directories and paths
- Using built-in Python modules
- Functions and loops
- Exception handling
- File automation

### Developed By
Dharani Sai Sree

Python Programming Intern – CodeAlpha
