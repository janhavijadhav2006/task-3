from PIL import Image

img = Image.open("encrypted.jpg")
pixels = img.load()

key = 50  # SAME KEY used in encryption

width, height = img.size

# Decrypt pixels
for x in range(width):
    for y in range(height):
        r, g, b = pixels[x, y]

        r = (r - key) % 256
        g = (g - key) % 256
        b = (b - key) % 256

        pixels[x, y] = (r, g, b)

img.save("decrypted.jpg")

print("Decryption Done!")
key = int(input("Enter encryption key: "))3