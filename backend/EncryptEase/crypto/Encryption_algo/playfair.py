def format_input(text):
    text = text.upper().replace("J", "I")
    result = ""
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'X'
        if a == b:
            result += a + 'X'
            i += 1
        else:
            result += a + b
            i += 2
    return result

def encrypt(text, key):
    return f"Encrypted (mock): {text} with key {key}"

def decrypt(text, key):
    return f"Decrypted (mock): {text} with key {key}"
