alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def caesar(original_text, shift_amount, encode_or_decode):
    output_text = ""
    if encode_or_decode == "decode":
        shift_amount *= -1
    for letter in original_text:
        if letter not in alphabet:
            output_text += letter
        else:
            shifted_position = alphabet.index(letter) + shift_amount
            shifted_position %= len(alphabet)
            output_text += alphabet[shifted_position]
    print(f"Here is the {encode_or_decode}d result: {output_text}")
    
should_continue = True
while should_continue:
    text = input("Type message to be decrypted or encrypted.\n")
    shift = int(input("Type the shift amount.\n"))
    direction = input("Tye 'encode' to encrypt and 'decode' to decrypt/\n" ).lower()
    caesar(original_text=text, shift_amount=shift, encode_or_decode=direction)
    restart = input("Enter 'yes' to continue, and 'no' to quit. \n").lower()
    if restart == 'no':
        should_continue = False
        print("GOODBYE1")