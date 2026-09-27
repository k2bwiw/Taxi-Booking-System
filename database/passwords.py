# Passwords are never saved as plain text. We save a "hash" instead:
# a scrambled version that can't be turned back into the password,
# but can be used to check if a typed password is correct.
from werkzeug.security import generate_password_hash, check_password_hash

def hash_password(password):
    return generate_password_hash(password)

def check_password(stored_hash, password):
    if not stored_hash:
        return False
    try:
        return check_password_hash(stored_hash, password)
    except ValueError: # stored value is not a hash (old plain text password)
        return False

# True if the saved value is already a hash (used when converting old passwords)
def is_hashed(value):
    return bool(value) and value.startswith(("scrypt:", "pbkdf2:"))
