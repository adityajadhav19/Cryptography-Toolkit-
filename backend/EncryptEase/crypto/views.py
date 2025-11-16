from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .Encryption_algo import caesar, matrix, vigenere, playfair, reverse
from .schemas import EncryptRequest, EncryptResponse
from .schemas import EmailRequest, EmailResponse
from utils.pdf_generator import create_pdf
from django.core.mail import EmailMessage

@api_view(['POST'])
def encrypt_text(request):
    text = request.data.get("text")
    algorithm = request.data.get("algorithm")
    key = request.data.get("key")

    if algorithm == "caesar":
        encrypted = caesar.encrypt(text, int(key))
    elif algorithm == "matrix":
        encrypted = matrix.encrypt(text, int(key))
    else:
        encrypted = text

    return Response({"encrypted_text": encrypted})


@api_view(['POST'])
def send_email(request):
    to_email = request.data.get("to_email")
    subject = request.data.get("subject")
    message = request.data.get("message")
    as_pdf = request.data.get("as_pdf", False)

    if as_pdf:
        pdf_path = create_pdf(message)
        email = EmailMessage(subject, "Attached encrypted file", to=[to_email])
        email.attach_file(pdf_path)
    else:
        email = EmailMessage(subject, message, to=[to_email])

    email.send()
    return Response({"status": "Email sent!"})
