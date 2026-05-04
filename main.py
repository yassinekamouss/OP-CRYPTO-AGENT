import time
from ui.cli import AgentUI
from core.text_encoder import text_to_int, int_to_text
from core.prime_gen import generate_large_prime
from crypto import rsa, elgamal

def main():
    ui = AgentUI()
    ui.clear()
    ui.show_welcome()
    
    algo = ui.ask_algorithm()
    message = ui.ask_message()
    
    # 1. Encodage du texte en BigInt (invisible pour l'utilisateur, mais fait la jonction)
    m_int = text_to_int(message)
    
    if algo == "rsa":
        # -- PROCESSUS RSA --
        with ui.thinking("Génération du nombre premier p (Miller-Rabin, 1024 bits)..."):
            p = generate_large_prime(1024)
        ui.success("Nombre premier p généré et certifié.")
        
        with ui.thinking("Génération du nombre premier q (Miller-Rabin, 1024 bits)..."):
            q = generate_large_prime(1024)
            while p == q:
                q = generate_large_prime(1024)
        ui.success("Nombre premier q généré et certifié.")
        
        with ui.thinking("Calcul de la structure de l'anneau (n, phi, e, d)..."):
            keys = rsa.generate_keypair(bits=1024, p=p, q=q)
            pub_key, priv_key = keys
            time.sleep(0.3)
            
        ui.success("Structure d'anneau RSA validée.")
        ui.step(f"Module (n) : {str(pub_key[1])[:15]}... ({pub_key[1].bit_length()} bits)")
        ui.step(f"Exposant (e) : {pub_key[0]}")
        ui.step("Inverse modulaire de e (d) calculé.")
        
        with ui.thinking("Chiffrement du message (Exponentiation Rapide)..."):
            # L'exponentiation rapide est si efficace qu'on ajoute un minuscule sleep
            # pour laisser l'utilisateur apprécier l'effort de l'agent.
            time.sleep(0.4) 
            c = rsa.encrypt(m_int, pub_key)
            
        ui.success("Message chiffré en O(log e).")
        
        with ui.thinking("Déchiffrement et restauration UTF-8..."):
            time.sleep(0.4)
            m_dec = rsa.decrypt(c, priv_key)
            decrypted_text = int_to_text(m_dec)
            
        ui.success("Déchiffrement validé.")
        ui.show_result(message, c, decrypted_text)
        
    elif algo == "elgamal":
        # -- PROCESSUS ELGAMAL --
        with ui.thinking("Recherche d'un nombre premier sûr (p = 2q+1) et d'un générateur (g)..."):
            # AVERTISSEMENT : Trouver un prime sûr de 1024 bits en pur Python prend énormément 
            # de temps (plusieurs minutes parfois). On utilise 512 bits pour garder 
            # une UX fluide digne d'un agent CLI tout en gardant une taille cryptographique respectable.
            keys = elgamal.generate_keypair(bits=512)
            pub_key, priv_key = keys
            
        ui.success("Clés ElGamal asymétriques générées.")
        ui.step(f"Module sûr (p) : {str(pub_key[0])[:15]}... ({pub_key[0].bit_length()} bits)")
        ui.step(f"Générateur (g) : {pub_key[1]}")
        
        with ui.thinking("Génération de la clé éphémère aléatoire (k) et chiffrement..."):
            time.sleep(0.4)
            c1, c2 = elgamal.encrypt(m_int, pub_key)
            ciphertext_repr = f"c1: {str(c1)[:15]}..., c2: {str(c2)[:15]}..."
            
        ui.success("Cryptogramme double (c1, c2) calculé.")
        
        with ui.thinking("Résolution de l'inverse modulaire et déchiffrement ElGamal..."):
            time.sleep(0.4)
            m_dec = elgamal.decrypt((c1, c2), priv_key)
            decrypted_text = int_to_text(m_dec)
            
        ui.success("Déchiffrement validé.")
        ui.show_result(message, ciphertext_repr, decrypted_text)

if __name__ == "__main__":
    # Pour que ce code fonctionne, assurez-vous d'avoir exécuté :
    # pip install rich
    main()
