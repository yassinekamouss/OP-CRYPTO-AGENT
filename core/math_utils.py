def fast_exp(base: int, exponent: int, modulus: int) -> int:
    """
    Implémentation manuelle de l'exponentiation rapide (Square and Multiply).
    Calcule (base^exponent) % modulus de manière optimisée.
    """
    if modulus == 1:
        return 0
    
    result = 1
    base = base % modulus
    
    while exponent > 0:
        # Si le bit de poids faible est 1 (exposant impair)
        if exponent % 2 == 1:
            result = (result * base) % modulus
            
        # Décalage d'un bit vers la droite (division par 2)
        exponent = exponent >> 1
        # Mise au carré de la base
        base = (base * base) % modulus
        
    return result

def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """
    Algorithme d'Euclide étendu.
    Retourne (pgcd, x, y) tels que a*x + b*y = pgcd(a, b).
    """
    if a == 0:
        return (b, 0, 1)
    
    gcd, x1, y1 = extended_gcd(b % a, a)
    
    # Mise à jour des coefficients x et y
    x = y1 - (b // a) * x1
    y = x1
    
    return (gcd, x, y)

def mod_inverse(e: int, phi: int) -> int:
    """
    Calcule l'inverse modulaire de e modulo phi.
    Cherche d tel que (e * d) % phi = 1.
    Lève une exception si l'inverse n'existe pas.
    """
    gcd, x, y = extended_gcd(e, phi)
    
    if gcd != 1:
        raise ValueError(f"L'inverse modulaire n'existe pas. Le PGCD de {e} et {phi} est {gcd}, pas 1.")
    
    # En Python, le modulo de nombres négatifs fonctionne correctement, 
    # mais on s'assure que le résultat soit positif
    return x % phi
