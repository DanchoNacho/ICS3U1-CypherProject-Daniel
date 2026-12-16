def letter_to_hex(letters):
    hexadecimal = ''
    for char in letters:
        if char.isupper():
            hexadecimal += (f"{(ord(char)):x}")
            print((ord(char)))
        elif char.islower():
            hexadecimal += (f"{(ord(char)):x}")#takes ord of the character then the :x converts to hex 
            print((ord(char)))
    return hexadecimal

print('test')
print(letter_to_hex('Can'))
