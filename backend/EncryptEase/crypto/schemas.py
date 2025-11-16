from pydantic import BaseModel

class EncryptRequest(BaseModel):
    text: str
    algorithm: str
    key: str = ""

class EncryptResponse(BaseModel):
    encrypted_text: str

class DecryptRequest(BaseModel):
    text: str
    algorithm: str
    key: str = ""

class DecryptResponse(BaseModel):
    decrypted_text: str

class EmailRequest(BaseModel):
    to_email: str
    subject: str
    message: str
    as_pdf: bool = False
