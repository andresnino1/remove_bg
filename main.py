# /// script
# dependencies = ["rembg[cpu]>=2.0", "pillow>=12.0"]
# requires-python = ">=3.10"
# ///



from rembg import remove
from PIL import Image

input_path = './input/image.png'
output_path = './output/image_no_bg.png'

input_image = Image.open(input_path)
output_image = remove(input_image)
output_image.save(output_path)
print("Background removed and saved to", output_path)



