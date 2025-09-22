🖼️ Image Resizer Tool

A simple Python project to resize images in bulk using Pillow (PIL)
.
This project takes images from an input folder, resizes them to fixed dimensions, and saves the output in a separate folder.

🚀 Features

✅ Bulk resize multiple images in one go

✅ Supports .jpg, .jpeg, .png formats

✅ Automatically creates output folder if not present

✅ Keeps original images safe in images/ folder

✅ Clean & beginner-friendly code

🛠️ Tech Stack

Language: Python 🐍

Library: Pillow (PIL)

Environment: Local machine (VS Code / Terminal)

📂 Project Structure
image_resizer/
│
├── images/        # Input images (original)
│     ├── img1.jpg
│     ├── img2.png
│
├── output/        # Resized images (auto-created)
│     ├── img1.jpg
│     ├── img2.png
│
├── resize.py      # Main Python script
└── README.md      # Project documentation

⚡ Installation & Setup

Clone this repo or download files

git clone https://github.com/username/image_resizer.git
cd image_resizer


Install dependencies

pip install pillow


Add your images to the images/ folder

Run the script

python resize.py

📝 Usage

Place all input images inside the images/ folder

Run the Python script

Resized images will be saved in the output/ folder

🎯 Example
Input → images/img1.jpg

(original size: 1200×800)

Output → output/img1.jpg

(resized: 300×300)

🔮 Future Enhancements

 Add option to choose custom size from user input

 Add option to maintain aspect ratio

 Add support for more formats (e.g., GIF, BMP)

 Create a simple GUI for non-coders

👨‍💻 Author

Manoj Sundar
📧 Email: manojsundar549@gmail.com
🔗 GitHub: manojmanvy