#Lab 5

def main():
    while True:
        choice = int(input("Decoding Menu\n-------------\n1. Decode hexadecimal\n2. Decode binary\n3. Convert binary to hexadecimal\n4. Quit\n\nPlease enter an option: "))

        if choice == 1:
            hex_num = input("Please enter the numeric string to convert: ")
            result = hex_string_decode(hex_num)
        elif choice == 2 or choice == 3:
            bin_num = input("Please enter the numeric string to convert: ")
            result = binary_string_decode(bin_num) if choice == 2 else binary_to_hex(bin_num)
        elif choice == 4:
            print("Goodbye!")
            break
        else:
            result = "N/A"

        print(f"Result: {result}\n")


def hex_char_decode(digit):
    if  digit == "A" or digit == "a":
        value = 10
    elif digit == "B" or digit == "b":
        value = 11
    elif digit == "C" or digit == "c":
        value = 12
    elif digit == "D" or digit == "d":
        value = 13
    elif digit == "E" or digit == "e":
        value = 14
    elif digit == "F" or digit == "f":
        value = 15
    else:
        value = int(digit)

    return value

def hex_string_decode(hex):
    if hex[0:2] == "0x":
        formatted_hex = hex[2:]
    else:
        formatted_hex = hex

    total = 0

    for index in range(0, len(formatted_hex)):
        total += hex_char_decode(formatted_hex[index]) * (16**(len(formatted_hex) - 1 - index))

    return total

def binary_string_decode(binary):
    if binary[0:2] == "0b":
        formatted_binary = binary[2:]
    else:
        formatted_binary = binary

    total = 0
    for index in range(0, len(formatted_binary)):
        total += int(formatted_binary[index]) * (2**(len(formatted_binary) - 1 - index))

    return total

def binary_to_hex(binary):
    decimal = binary_string_decode(binary)
    hexadecimal = ""

    while decimal > 0:
        reminder = decimal%16

        if reminder == 10:
            value = "A"
        elif reminder == 11:
            value = "B"
        elif reminder == 12:
            value = "C"
        elif reminder == 13:
            value = "D"
        elif reminder == 14:
            value = "E"
        elif reminder == 15:
            value = "F"
        else:
            value = str(reminder)

        hexadecimal = value + hexadecimal

        decimal//=16

    return hexadecimal

if __name__ == '__main__':
    main()