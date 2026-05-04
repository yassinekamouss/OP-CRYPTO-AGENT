import unittest
import os
import ast
import sys

# Ajout du dossier racine au sys.path pour les imports absolus
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.text_encoder import text_to_int, int_to_text
from crypto import rsa, elgamal

class TestCryptographySuite(unittest.TestCase):
    
    def test_encoding_utf8(self):
        """Test d'encodage (UTF-8) avec des caractères complexes."""
        original = "TP_Crypto_2024! L'implémentation fonctionne 🚀"
        m_int = text_to_int(original)
        decrypted = int_to_text(m_int)
        self.assertEqual(original, decrypted, "Le texte déchiffré doit être strictement identique à l'original (UTF-8, emojis).")

    def test_rsa_strict_key_size(self):
        """Test de taille stricte pour RSA (2048 bits)."""
        # Génération d'une clé de 1024 bits pour p et q -> 2048 bits pour n
        keys = rsa.generate_keypair(bits=1024)
        pub_key, _ = keys
        n = pub_key[1]
        
        self.assertEqual(n.bit_length(), 2048, f"Le module n doit faire exactement 2048 bits. Taille obtenue : {n.bit_length()}")

    def test_elgamal_indistinguishability(self):
        """Test d'indistinguabilité (ElGamal) pour vérifier la clé éphémère k."""
        # 128 bits suffisent pour ce test sans bloquer l'exécution de la suite
        keys = elgamal.generate_keypair(bits=128)
        pub_key, _ = keys
        
        m = text_to_int("Secret")
        c1_a, c2_a = elgamal.encrypt(m, pub_key)
        c1_b, c2_b = elgamal.encrypt(m, pub_key)
        
        # Les cryptogrammes doivent être strictement différents pour le même message
        self.assertNotEqual((c1_a, c2_a), (c1_b, c2_b), "Deux chiffrements du même message doivent produire des cryptogrammes différents (Preuve de k aléatoire).")

    def test_rsa_math_integrity(self):
        """Test d'intégrité mathématique pure pour RSA."""
        # Un module réduit pour la rapidité des tests mathématiques
        keys = rsa.generate_keypair(bits=256)
        pub_key, priv_key = keys
        
        m = 123456789
        # m^e mod n
        c = rsa.encrypt(m, pub_key)
        # c^d mod n
        m_dec = rsa.decrypt(c, priv_key)
        
        self.assertEqual(m, m_dec, "L'opération (m^e)^d mod n doit obligatoirement restaurer m.")

    def test_no_external_crypto_dependencies(self):
        """Test d'audit du code : aucune librairie tierce de cryptographie n'est importée dans /core."""
        core_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'core'))
        forbidden_libs = ['cryptography', 'Crypto', 'hashlib', 'ssl', 'OpenSSL', 'pycryptodome']
        
        for filename in os.listdir(core_dir):
            if filename.endswith('.py'):
                filepath = os.path.join(core_dir, filename)
                with open(filepath, 'r', encoding='utf-8') as f:
                    # Analyse formelle de l'arbre syntaxique Python (AST) du fichier
                    tree = ast.parse(f.read(), filename=filepath)
                    
                    for node in ast.walk(tree):
                        if isinstance(node, ast.Import):
                            for alias in node.names:
                                lib_name = alias.name.split('.')[0]
                                self.assertNotIn(lib_name, forbidden_libs, 
                                                 f"INTERDIT: Librairie tierce '{alias.name}' trouvée dans core/{filename}")
                        elif isinstance(node, ast.ImportFrom):
                            if node.module:
                                lib_name = node.module.split('.')[0]
                                self.assertNotIn(lib_name, forbidden_libs, 
                                                 f"INTERDIT: Librairie tierce '{node.module}' trouvée dans core/{filename}")

if __name__ == '__main__':
    unittest.main()
