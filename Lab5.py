#Lab 5


def main():
    while True:
        choice = int(input("Decoding Menu\n-------------\n1. Decode hexadecimal\n2. Decode binary\n3. Convert binary to hexadecimal\n4. Quit\n\nPlease enter an option: "))

        if choice == 1:
            digit = input("Please enter the numeric string to convert: ")
            print(f"result {hex_char_decode(digit)}")



def hex_char_decode(digit):
    if digit[0:2] == "0x":
        formatted_digit = digit[2:]
    else:
        formatted_digit = digit

    total = 0
    for index in range(0, len(formatted_digit)):

        char = formatted_digit[index]

        if  char == "A" or char == "a":
            value = 10
        elif char == "B" or char == "b":
            value = 11
        elif char == "C" or char == "c":
            value = 12
        elif char == "D" or char == "d":
            value = 13
        elif char == "E" or char == "e":
            value = 14
        elif char == "F" or char == "f":
            value = 15
        else:
            value = int(formatted_digit[char])

        total += value * (16**(len(formatted_digit) - index - 1))

    return str(total)


if __name__ == '__main__':
    main()