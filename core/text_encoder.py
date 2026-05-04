def text_to_int(text: str) -> int:
    """
    Convertit une chaîne de caractères en un grand entier (BigInt).
    Encode d'abord en UTF-8, puis convertit les octets en entier (big-endian).
    """
    # Conversion du texte en bytes (UTF-8)
    text_bytes = text.encode('utf-8')
    # Conversion des bytes en entier géant
    return int.from_bytes(text_bytes, byteorder='big')

def int_to_text(number: int) -> str:
    """
    Convertit un grand entier en chaîne de caractères.
    """
    # Calcul du nombre d'octets nécessaires pour représenter l'entier
    # (number.bit_length() + 7) // 8 donne le nombre exact de bytes
    num_bytes = (number.bit_length() + 7) // 8
    
    # On gère le cas particulier de 0
    if num_bytes == 0:
        num_bytes = 1
        
    try:
        # Reconversion de l'entier vers bytes, puis décodage en texte
        text_bytes = number.to_bytes(num_bytes, byteorder='big')
        return text_bytes.decode('utf-8')
    except UnicodeDecodeError:
        # En cas de problème de déchiffrement (ex: mauvaise clé), 
        # le résultat ne sera pas de l'UTF-8 valide.
        raise ValueError("Erreur de décodage : les données déchiffrées ne sont pas du texte valide.")
