def encrypt(text, key):
    result = ""
    for char in text:
        if char.isalpha():
            shift = 65 if char.isupper() else 97
            result += chr((ord(char) + int(key) - shift) % 26 + shift)
        else:
            result += char
    return result

def decrypt(text, key):
    return encrypt(text, -int(key))
