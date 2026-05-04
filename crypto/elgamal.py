import random
from core.prime_gen import generate_safe_prime
from core.math_utils import fast_exp, mod_inverse

def find_generator(p: int, q: int) -> int:
    """
    Trouve un générateur g pour le groupe multiplicatif modulo p.
    Puisque p est un nombre premier sûr (p = 2q + 1), les facteurs premiers 
    de phi(p) = p - 1 sont 2 et q.
    Un entier g est un générateur si g^2 != 1 mod p ET g^q != 1 mod p.
    """
    while True:
        g = random.randrange(2, p - 1)
        if fast_exp(g, 2, p) != 1 and fast_exp(g, q, p) != 1:
            return g

def generate_keypair(bits: int = 1024) -> tuple[tuple[int, int, int], tuple[int, int]]:
    """
    Génère une paire de clés ElGamal (Publique, Privée).
    Retourne ((p, g, h), (p, x)).
    """
    # 1. Générer un nombre premier sûr p (tel que p = 2q + 1)
    p, q = generate_safe_prime(bits)
    
    # 2. Trouver un générateur du groupe modulo p
    g = find_generator(p, q)
    
    # 3. Choisir la clé privée x aléatoirement dans [2, p-2]
    x = random.randrange(2, p - 1)
    
    # 4. Calculer la clé publique h = g^x mod p
    h = fast_exp(g, x, p)
    
    # Clé publique : (p, g, h), Clé privée : (p, x)
    return ((p, g, h), (p, x))

def encrypt(m: int, public_key: tuple[int, int, int]) -> tuple[int, int]:
    """
    Chiffre un message (entier) avec la clé publique ElGamal.
    Retourne le couple de cryptogrammes (c1, c2).
    """
    p, g, h = public_key
    
    if m >= p:
        raise ValueError("Le message est trop grand pour ce module (M doit être strictement inférieur à p).")
        
    # Choix de la clé éphémère k, aléatoire dans [2, p-2]
    k = random.randrange(2, p - 1)
    
    # c1 = g^k mod p
    c1 = fast_exp(g, k, p)
    
    # c2 = m * h^k mod p
    s = fast_exp(h, k, p)
    c2 = (m * s) % p
    
    return (c1, c2)

def decrypt(ciphertext: tuple[int, int], private_key: tuple[int, int]) -> int:
    """
    Déchiffre le couple (c1, c2) avec la clé privée ElGamal.
    """
    c1, c2 = ciphertext
    p, x = private_key
    
    # s = c1^x mod p
    s = fast_exp(c1, x, p)
    
    # s_inv = s^(-1) mod p
    s_inv = mod_inverse(s, p)
    
    # m = c2 * s_inv mod p
    m = (c2 * s_inv) % p
    
    return m
