import os


def welcome():
    print("Welcome to the Caesar Cipher")
    print("This program encrypts and decrypts text using the Caesar Cipher.")

def is_file(filename):
    if os.path.isfile(filename):
        return True
    else:
        return False

def encrypt(message, shift):
    result = ""
    for char in message:
        if char.islower():
            result = result + chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        elif char.isupper():
            result = result + chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        else:
            result = result + char
    return result

def decrypt(message, shift):
    result = ""
    for char in message:
        if char.islower():
            result = result + chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
        elif char.isupper():
            result = result + chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
        else:
            result = result + char
    return result

def write_messages(messages):
    f = open("results.txt", "w")
    for message in messages:
        f.write(message + "\n")
    f.close()

def process_file(filename, operation, shift):
    messages = []
    f = open(filename, "r")
    lines = f.readlines()
    for line in lines:
        line = line.strip()
        if operation == 'e':
            messages.append(encrypt(line, shift))
        else:
            messages.append(decrypt(line, shift))
    f.close()
    return messages

def message_or_file():
    while True:
        operation = input("Would you like to encrypt (e) or decrypt (d): ")
        operation = operation.lower()
        if operation == 'e' or operation == 'd':
            break
        else:
            print("Invalid Mode")

    while True:
        source = input("Would you like to read from a file (f) or the console (c)? ")
        source = source.lower()
        if source == 'f' or source == 'c':
            break
        else:
            print("Invalid input method")

    if source == 'f':
        while True:
            filename = input("Enter a filename: ")
            if is_file(filename):
                break
            else:
                print("Invalid Filename")
        message = None
    else:
        message = input("What message would you like to enter: ")
        message = message.upper()
        filename = None

    while True:
        shift = input("What is the shift number (0-25): ")
        if shift.isdigit():
            shift = int(shift)
            if shift >= 0 and shift <= 25:
                break
            else:
                print("Number must be between 0 and 25")
        else:
            print("Please enter a number")

    return operation, message, filename, shift

def main():
    welcome()

    while True:
        operation, message, filename, shift = message_or_file()

        if filename != None:
            results = process_file(filename, operation, shift)
            write_messages(results)
            print("Output written to results.txt")
        else:
            if operation == 'e':
                print(encrypt(message, shift))
            else:
                print(decrypt(message, shift))

        again = input("Would you like to encrypt or decrypt another message? (y/n): ")
        again = again.lower()
        if again != 'y':
            print("Thanks for using the program, goodbye!")
            break

main()
