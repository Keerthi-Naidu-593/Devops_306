
def encrypt(message, key):
    result = ""

    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            new_char = chr((ord(char) - base + key) % 26 + base)
            result += new_char
        else:
            result += char

    return result


def decrypt(message, key):
    return encrypt(message, -key)


print("===== DIGITAL DETECTIVE =====")
print("1. Encrypt Message")
print("2. Decrypt Message")

choice = input("Choose an option: ")

message = input("Enter your message: ")
key = int(input("Enter secret key (1-25): "))

if choice == "1":
    print("\nEncrypted Message:")
    print(encrypt(message, key))

elif choice == "2":
    print("\nDecrypted Message:")
    print(decrypt(message, key))

else:
    print("Invalid choice!")
