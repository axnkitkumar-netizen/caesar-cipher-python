def encrypt(text, shift):
    result = ""

    for ch in text:
        if ch.isalpha():
            if ch.isupper():
                result += chr((ord(ch) - 65 + shift) % 26 + 65)
            else:
                result += chr((ord(ch) - 97 + shift) % 26 + 97)
        else:
            result += ch

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


print("=== Caesar Cipher ===")

message = input("Enter message: ")
shift = int(input("Enter shift value: "))

print("\n1. Encrypt")
print("2. Decrypt")

choice = input("Choose option (1/2): ")

if choice == "1":
    print("Encrypted Text:", encrypt(message, shift))
elif choice == "2":
    print("Decrypted Text:", decrypt(message, shift))
else:
    print("Invalid Choice")