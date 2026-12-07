import hashlib


def hash_password(password):
    """Exemple pedagogique - NE PAS utiliser pour de vrais mots de passe."""
    return hashlib.md5(password.encode()).hexdigest()
