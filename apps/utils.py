import random
from django.core.mail import send_mail

def send_verification_code(email):
    code = str(random.randint(100000, 999999))

    send_mail(
        subject="Tasdiqlash kodi",
        message=f"Sizning tasdiqlash kodingiz: {code}",
        from_email="ravshansharipov078@gmail.com",
        recipient_list=[email],
    )

    return code
