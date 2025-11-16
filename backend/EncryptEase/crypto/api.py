from ninja import Router
from pydantic import BaseModel
from .utils.pdf_generator import create_pdf
from django.core.mail import EmailMessage
from crypto.Encryption_algo.ceasar import encrypt as caesar_encrypt, decrypt as caesar_decrypt
from crypto.Encryption_algo.matrix import encrypt as matrix_encrypt, decrypt as matrix_decrypt
from crypto.Encryption_algo.vigenere import encrypt as vigenere_encrypt, decrypt as vigenere_decrypt
from crypto.Encryption_algo.rsa import encrypt as rsa_encrypt, decrypt as rsa_decrypt
from crypto.Encryption_algo.rail_fence import encrypt as rail_fence_encrypt, decrypt as rail_fence_decrypt
from crypto.Encryption_algo.playfair import encrypt as playfair_encrypt, decrypt as playfair_decrypt
from crypto.Encryption_algo.reverse import encrypt as reverse_encrypt, decrypt as reverse_decrypt
from .schemas import EncryptRequest, EncryptResponse, DecryptRequest, DecryptResponse, EmailRequest



router = Router()
ALGORITHMS = {
    "caesar": {
        "encrypt": lambda text, key: caesar_encrypt(text, int(key)),
        "decrypt": lambda text, key: caesar_decrypt(text, int(key))
    },
    "matrix": {
        "encrypt": lambda text, key: matrix_encrypt(text, int(key)),
        "decrypt": lambda text, key: matrix_decrypt(text, int(key))
    },
    "vigenere": {
        "encrypt": lambda text, key: vigenere_encrypt(text, key),
        "decrypt": lambda text, key: vigenere_decrypt(text, key)
    },
    "rsa": {
        "encrypt": lambda text, key: rsa_encrypt(text, key),
        "decrypt": lambda text, key: rsa_decrypt(text, key)
    },
    "rail_fence": {
        "encrypt": lambda text, key: rail_fence_encrypt(text, int(key)),
        "decrypt": lambda text, key: rail_fence_decrypt(text, int(key))
    },
    "playfair": {
        "encrypt": lambda text, key: playfair_encrypt(text, key),
        "decrypt": lambda text, key: playfair_decrypt(text, key)
    },
    "reverse": {
        "encrypt": lambda text, key=None: reverse_encrypt(text),
        "decrypt": lambda text, key=None: reverse_decrypt(text)
    }
}

@router.post("/encrypt", response=EncryptResponse)
def encrypt_text(request, data: EncryptRequest):
    algorithm = data.algorithm.lower()
    func = ALGORITHMS.get(algorithm, {}).get("encrypt")

    if func:
        try:
            encrypted = func(data.text, data.key)
        except Exception as e:
            return {"encrypted_text": f"Error: {str(e)}"}
    else:
        encrypted = "Invalid algorithm selected"

    return {"encrypted_text": encrypted}


@router.post("/decrypt", response=DecryptResponse)
def decrypt_text(request, data: DecryptRequest):
    algorithm = data.algorithm.lower()
    func = ALGORITHMS.get(algorithm, {}).get("decrypt")

    if func:
        try:
            decrypted = func(data.text, data.key)
        except Exception as e:
            return {"decrypted_text": f"Error: {str(e)}"}
    else:
        decrypted = "Invalid algorithm selected"

    return {"decrypted_text": decrypted}


@router.post("/send-email")
def send_email(request, data: EmailRequest):
    if data.as_pdf:
        pdf_path = create_pdf(data.message)
        email = EmailMessage(data.subject, "Encrypted content attached.", to=[data.to_email])
        email.attach_file(pdf_path)
    else:
        email = EmailMessage(data.subject, data.message, to=[data.to_email])

    email.send()
    return {"status": "Email sent!"}
