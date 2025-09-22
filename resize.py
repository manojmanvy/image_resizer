import os
from PIL import Image   # pip install pillow

# ---- INPUT & OUTPUT FOLDER PATHS ----
input_folder = "images"   # ungal original photos iruka folder
output_folder = "output"  # resize panna save agura folder

# Output folder exist aagadha nu check panni create pannum
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# ---- RESIZE DIMENSIONS ----
new_width = 300
new_height = 300

# ---- MAIN LOGIC ----
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".jpg", ".jpeg", ".png")):  # only image files
        img_path = os.path.join(input_folder, filename)   # input image path
        img = Image.open(img_path)                       # open image

        # Resize pannudhu
        resized_img = img.resize((new_width, new_height))

        # Save pannudhu output folder la
        save_path = os.path.join(output_folder, filename)
        resized_img.save(save_path)

        print(f"✅ Resized and saved: {save_path}")

print("🎉 All images resized successfully!")
