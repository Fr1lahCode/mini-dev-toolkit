import random
import string

def generate_password(length: int) -> str:
    """
    Generate a random password using letters, digits and symbols.
    """
    chars = string.ascii_letters + string.digits + "!@#$%"
    return ''.join(random.choice(chars) for _ in range(length))