# validator.py

def valida_cap(cap):
    """Valida il codice di avviamento postale (CAP) italiano."""
    return len(cap) == 5 and cap.isdigit()

def valida_telefono(telefono):
    """Valida il numero di telefono con prefisso internazionale."""
    if telefono.startswith('+'):
        parts = telefono[1:].split()
        if len(parts) >= 2 and parts[0].isdigit() and parts[1].isdigit():
            return True
    return False

def valida_email(email):
    """Valida l'indirizzo email."""
    if email.count('@') == 1:  # Controlla che ci sia esattamente una chiocciola
        username, domain = email.split('@', 1)
        if username and domain and '.' in domain:
            return True
    return False
