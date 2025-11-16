def generate_key(text, key):
    key = list(key)
    if len(text) == len(key):
        return "".join(key)
    else:
        for i in range(len(text) - len(key)):
            key.append(key[i % len(key)])
    return "".join(key)

def encrypt(text, key):
    key = generate_key(text, key)
    cipher = ''
    for i in range(len(text)):
        if text[i].isalpha():
            shift = 65 if text[i].isupper() else 97
            cipher += chr((ord(text[i]) + ord(key[i]) - 2 * shift) % 26 + shift)
        else:
            cipher += text[i]
    return cipher

def decrypt(cipher, key):
    key = generate_key(cipher, key)
    text = ''
    for i in range(len(cipher)):
        if cipher[i].isalpha():
            shift = 65 if cipher[i].isupper() else 97
            text += chr((ord(cipher[i]) - ord(key[i]) + 26) % 26 + shift)
        else:
            text += cipher[i]
    return text
