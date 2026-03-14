from PIL import Image

# Load image
img = Image.open("photo.jpg")
pixels = img.load()

key = 50  # You can change this

width, height = img.size

# Encrypt pixels
for x in range(width):
    for y in range(height):
        r, g, b = pixels[x, y]

        r = (r + key) % 256
        g = (g + key) % 256
        b = (b + key) % 256

        pixels[x, y] = (r, g, b)

img.save("encrypted.jpg")

print("Encryption Done!")