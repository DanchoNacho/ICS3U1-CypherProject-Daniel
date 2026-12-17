import cv2

#read the image
img = cv2.imread('TestImage.jpg')

def letter_to_hex(letters):
    hexadecimal = '' 

    #for char in the string
    for char in letters: 

        #take the ord of the character and turn it to hex
        if char.isupper():
            hexadecimal += (f"{(ord(char)):x}") 
        elif char.islower():
            #the :x turns the string into hexadecimal
            hexadecimal += (f"{(ord(char)):x}")
    return hexadecimal

def encrypt(text, image):

    pixel_count = 0

    text_in_color = []

    #Formatting the image 
    image = cv2.resize(img, (480, 640))
    height, width = image.shape[:2]
    print('Formated Image Width: ' + str(width))
    print('Formated Image Height: ' + str(height))

    #Calculate ammount of pixels in image
    for column in range(height):
        for pixel in range(width):
            pixel_count += 1


    # if the image was divided into sections
    # how many sections would there be if it were divided by
    # the length of the text
    char_interval = pixel_count // len(text)

    #for every character in the text
    for char in text:
        #assign each character a color
        char_color = letter_to_hex(char)
        #add each letters respective color to a list
        text_in_color.append(char_color)

        


    print(char_interval)

    print(str(pixel_count) + " Pixels")


    
    
    key = 4
    ac = 0

    #example of turning every 4th pixel red
    for column in range(height):
        for pixel in range(width):
                if ac == 4:
                    img[column, pixel] = [0, 0, 255]
                    ac = 0
                else:
                    ac += 1

def output(image):
    #display the image
    cv2.imwrite('output.jpg', image)

    #show the image in a UI window
    cv2.imshow("image window", image)
    cv2.waitKey(0)


encrypt('Lucas Figuera John Nogueria', img)