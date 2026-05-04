import random
from core.prime_gen import generate_large_prime
from core.math_utils import fast_exp, mod_inverse, extended_gcd

def generate_keypair(bits: int = 1024, p: int = None, q: int = None) -> tuple[tuple[int, int], tuple[int, int]]:
    """
    Génère une paire de clés RSA (Publique, Privée).
    Retourne ((e, n), (d, n)).
    """
    # 1. Générer deux nombres premiers distincts p et q (si non fournis)
    if p is None:
        p = generate_large_prime(bits)
    if q is None:
        q = generate_large_prime(bits)
        while p == q:
            q = generate_large_prime(bits)
        
    # 2. Calculer le module n
    n = p * q
    
    # 3. Calculer l'indicatrice d'Euler phi(n)
    phi = (p - 1) * (q - 1)
    
    # 4. Choisir l'exposant public e
    # 65537 (2^16 + 1) est un standard car il a seulement deux bits à 1, 
    # ce qui rend le chiffrement très rapide via Square & Multiply.
    e = 65537
    
    # On vérifie que e et phi sont premiers entre eux
    gcd, _, _ = extended_gcd(e, phi)
    if gcd != 1:
        # Cas extrêmement rare : si 65537 ne marche pas, on en cherche un autre
        e = 3
        while extended_gcd(e, phi)[0] != 1:
            e += 2
            
    # 5. Calculer l'exposant privé d (inverse modulaire de e modulo phi)
    d = mod_inverse(e, phi)
    
    # Clé publique : (e, n), Clé privée : (d, n)
    return ((e, n), (d, n))

def encrypt(m: int, public_key: tuple[int, int]) -> int:
    """
    Chiffre un message (entier) avec la clé publique RSA.
    C = M^e mod n
    """
    e, n = public_key
    if m >= n:
        raise ValueError("Le message est trop grand pour cette taille de clé (M doit être strictement inférieur à n).")
        
    return fast_exp(m, e, n)

def decrypt(c: int, private_key: tuple[int, int]) -> int:
    """
    Déchiffre un cryptogramme avec la clé privée RSA.
    M = C^d mod n
    """
    d, n = private_key
    return fast_exp(c, d, n)
