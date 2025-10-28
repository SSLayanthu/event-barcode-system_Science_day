import qrcode
import os
import barcode
from barcode.writer import ImageWriter
from uuid import uuid4
from PIL import Image
from .config import BASE_URL

BASE_STATIC = os.path.join(os.path.dirname(__file__), 'static')

def generate_applicant_id():
    return str(uuid4())

def generate_barcode_png(applicant_id: str) -> str:
    """Generate Code128 barcode and return relative path"""
    EAN = barcode.get_barcode_class('code128')
    file_path = os.path.join(BASE_STATIC, 'barcodes', f"{applicant_id}.png")
    ean = EAN(applicant_id, writer=ImageWriter())
    ean.save(file_path[:-4])  # python-barcode appends extension
    return os.path.relpath(file_path, os.path.dirname(os.path.dirname(__file__)))

def generate_qr_for_session(session_id: str, kind='register') -> str:
    url = f"{BASE_URL}/?session={session_id}" if kind=='register' else f"{BASE_URL}/feedback?session={session_id}"
    img = qrcode.make(url)
    path = os.path.join(BASE_STATIC, f"{kind}_{session_id}.png")
    img.save(path)
    return os.path.relpath(path, os.path.dirname(os.path.dirname(__file__)))
