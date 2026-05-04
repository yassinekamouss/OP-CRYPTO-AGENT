import random
from core.math_utils import fast_exp

# Petits nombres premiers pour une vérification rapide (optimisation)
SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 
                101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199]

def is_divisible_by_small_prime(n: int) -> bool:
    """Filtre de base pour éliminer rapidement les nombres non premiers."""
    for p in SMALL_PRIMES:
        if n % p == 0:
            return True
    return False

def miller_rabin(n: int, k: int = 40) -> bool:
    """
    Test de primalité probabiliste de Miller-Rabin.
    Retourne True si n est 'probablement' premier (avec une très grande certitude), False s'il est composé.
    """
    if n == 2 or n == 3:
        return True
    if n <= 1 or n % 2 == 0:
        return False

    # Trouver r et d tels que n - 1 = 2^r * d (avec d impair)
    r = 0
    d = n - 1
    while d % 2 == 0:
        r += 1
        d //= 2

    # Effectuer k tests
    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = fast_exp(a, d, n)
        
        if x == 1 or x == n - 1:
            continue
            
        is_composite = True
        for _ in range(r - 1):
            x = fast_exp(x, 2, n)
            if x == n - 1:
                is_composite = False
                break
                
        if is_composite:
            return False
            
    return True

def generate_large_prime(bits: int = 1024) -> int:
    """
    Génère un grand nombre premier aléatoire de la taille (bits) spécifiée.
    """
    while True:
        # Générer un nombre impair aléatoire
        p = random.getrandbits(bits)
        # S'assurer que les DEUX bits de poids fort sont à 1 (pour garantir que p*q fera exactement 2*bits)
        # et le bit de poids faible à 1 (pour garantir un nombre impair)
        p |= (3 << (bits - 2)) | 1
        
        # Filtrage rapide
        if is_divisible_by_small_prime(p):
            continue
            
        # Test lourd (Miller-Rabin)
        if miller_rabin(p):
            return p

def generate_safe_prime(bits: int = 1024) -> tuple[int, int]:
    """
    Génère un nombre premier sûr p tel que p = 2q + 1, où q est aussi premier.
    Essentiel pour la sécurité d'ElGamal.
    Retourne (p, q).
    """
    while True:
        # On génère q de taille bits-1
        q = generate_large_prime(bits - 1)
        p = 2 * q + 1
        
        # On teste si p est premier
        if miller_rabin(p):
            return p, q
