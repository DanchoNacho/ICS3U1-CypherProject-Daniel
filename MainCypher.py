import cv2

img = cv2.imread('TestImage.jpg')

img = cv2.resize(img, (480, 640))

height, width, channels = img.shape

print('width: ' + str(width))
print('height: ' + str(height))

def letter_to_hex(letters):
    hexadecimal = ''
    for char in letters:
        if char.isupper():
            hexadecimal += (f"{(ord(char)):x}")
        elif char.islower():
            hexadecimal += (f"{(ord(char)):x}")#takes ord of the character then the :x converts to hex 
    return hexadecimal

key = 4
ac = 0

for column in range(height):
    for pixel in range(width):
            if ac == 8:
                img[column, pixel] = [0, 0, 255]
                ac = 0
            else:
                 ac += 1

cv2.imwrite('output.jpg', img)

cv2.imshow("image window", img)

cv2.waitKey(0)