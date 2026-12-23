import cv2

#read the image
img = cv2.imread('TestImage.jpg')

def letter_to_hex(text):
    hexlist = []
    sliced_text = []
    #for char in the string
    
    interval = 3
    accumulator = 1
    text_accumulator = ''
    
    if (len(text) + 1) % 3 == 0:
        text += ' '
        print('WARNING: (length of text divided by 3 has a remainder): 2 spaces were added to text to make it divisible by 3')
    elif (len(text) + 2) % 3 == 0:
        text += '  '
        print('WARNING: (length of text divided by 3 has a remainder): 2 spaces were added to text to make it divisible by 3')
    elif (len(text) % 3) == 0:
        print('NOTE: (length of text mod 3 = 0): text was not modified')
        
    print('NOTE: Text = {' + text + '}')
        
    
    
    for char in text:
        print(char)
        if accumulator >= interval:
            
            sliced_text.append(text_accumulator)
            text_accumulator = ''
            accumulator = 0
            
        else:
            
            text_accumulator += char
            accumulator += 1
    
        
    
    #for char in letters: 

        #take the ord of the character and turn it to hex
        #if char.isupper():
            #hexlist.append((f"{(ord(char)):x}"))
       # elif char.islower():
            #the :x turns the string into hexadecimal
            #hexlist.append((f"{(ord(char)):x}"))
    return sliced_text

def encrypt(text, key, image):

    pixel_count = 0
    text_in_color = []
    
    image_height = 640
    image_width = 480

    #Formatting the image 
    image = cv2.resize(img, (image_width, image_height))

    #Calculate ammount of pixels in image
    for column in range(image_height):
        for pixel in range(image_height):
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

    #example of turning every 4th pixel red

def output(image):
    #display the image
    cv2.imwrite('output.jpg', image)

    #show the image in a UI window
    cv2.imshow("image window", image)
    cv2.waitKey(0)


print(letter_to_hex("test"))