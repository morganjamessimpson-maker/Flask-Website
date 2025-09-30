from PIL import Image, ImageOps
import os

# Folder with original images
input_folder = r"c:\Users\annec\Downloads\—Pngtree—speaker_1003589.png"
# Folder to save silhouettes
output_folder = r"C:\Users\annec\Downloads"
os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.lower().endswith((".png", ".jpg", ".jpeg")):
        filepath = os.path.join(input_folder, filename)
        img = Image.open(filepath).convert("RGBA")

        # Make black silhouette
        datas = img.getdata()
        new_data = []
        for item in datas:
            # Keep transparency if present
            if item[3] == 0:
                new_data.append(item)
            else:
                new_data.append((0, 0, 0, 255))
        img.putdata(new_data)

        # Save silhouette
        out_path = os.path.join(output_folder, filename)
        img.save(out_path)

print("All images converted to silhouettes!")
