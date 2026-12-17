import cv2

img = cv2.imread('TestImage.jpg')

def letter_to_hex(letters):
    hexadecimal = ''
    for char in letters:
        if char.isupper():
            hexadecimal += (f"{(ord(char)):x}")
        elif char.islower():
            hexadecimal += (f"{(ord(char)):x}")#takes ord of the character then the :x converts to hex 
    return hexadecimal

def encrypt(text, image):

    img = cv2.resize(img, (480, 640))

    height, width = image.shape

    print('Formated Image Width: ' + str(width))
    print('Formated Image Height: ' + str(height))

    key = 4
    ac = 0

    for column in range(height):
        for pixel in range(width):
                if ac == 4:
                    img[column, pixel] = [0, 0, 255]
                    ac = 0
                else:
                    ac += 1

def output(image):
    cv2.imwrite('output.jpg', image)
    cv2.imshow("image window", image)
    cv2.waitKey(0)