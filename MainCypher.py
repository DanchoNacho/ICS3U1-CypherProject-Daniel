""" Program Outline

Step 1: Initialise opencv library

Step 2: Read the image with cv2

Step 3: Access the text the user wants to encrypt (input())

Step 4: take the text and make it divisible by 3 by adding zeros
        this makes it so each part of the text can be turned into
        a hexidecimal color using ord() without cutting off the text 
        at any point ["Hello World" ---> "Hello World "  ] 
                                                     added space at the end           
                                                                
        
Step 5: Take the text thats divisible by 3 and slice it into chunks of 
        3 characters "Hello World" --> "Hel", "lo ", "Wor", "ld "
        take those chunks and append them to a list

Step 6: Take the list of 3 character strings and make an algorithm that combines
        each characters ord() into binary/hexadecimal color

Step 7: Count out the pixels of the image

Step 8: Evenly space out each color and write over the color a pixel of the image

        For example, if the text has 3 chunks of 3 character stings and the image 
        has 100,000 pixels change pixel 0, then pixel 50,000 then pixel 100,000
        
Step 9: Output the encrypted image

"""

#start of program 
import cv2

#Step 1 - 2:
def initialize(): 
    #read the image
    img = cv2.imread('TestImage.jpg')

#Step 3:
def text_prompt():
    
    print("Enter text you want to encrypt: ")
    input_string = input()
    
    return input_string

#Step 4:
def text_checker(text):
    hexlist = []
    sliced_text = []
    #for char in the string
    
    interval = 3
    accumulator = 1
    text_accumulator = ''
    
    if text == None:
        print("ERROR: Invalid text, please enter a valid string")
    elif (len(text) + 1) % 3 == 0:
        text += ' '
        print('WARNING: (length of text divided by 3 has a remainder): 2 spaces were added to the text to make it divisible by 3')
    elif (len(text) + 2) % 3 == 0:
        text += '  '
        print('WARNING: (length of text divided by 3 has a remainder): 2 spaces were added to the text to make it divisible by 3')
    elif (len(text) % 3) == 0:
        print('NOTE: (length of text mod 3 = 0): text was not modified')
    
        
    print('NOTE: Text = {' +  text  + '}')
    
    return text

#Step 5:
def text_slicer(text):
    accumulator = 0
    interval = 3
    text_accumulator = ''
    sliced_text = []
    
    for char in text:
        print(char)
        if accumulator >= interval:
                
            sliced_text.append(text_accumulator)
            text_accumulator = ''
            accumulator = 0
                
        else:
                
            text_accumulator += char
            accumulator += 1
            
    return sliced_text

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


print(text_slicer("test  "))