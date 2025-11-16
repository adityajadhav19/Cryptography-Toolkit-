import base64

def generate_keys():
    key = RSA.generate(2048)
    private_key = key.export_key()
    public_key = key.publickey().export_key()
    return private_key.decode(), public_key.decode()

def encrypt(text, pub_key_str):
    pub_key = RSA.import_key(pub_key_str)
    cipher = PKCS1_OAEP.new(pub_key)
    encrypted = cipher.encrypt(text.encode())
    return base64.b64encode(encrypted).decode()

def decrypt(cipher_text, priv_key_str):
    priv_key = RSA.import_key(priv_key_str)
    cipher = PKCS1_OAEP.new(priv_key)
    decrypted = cipher.decrypt(base64.b64decode(cipher_text))
    return decrypted.decode()
