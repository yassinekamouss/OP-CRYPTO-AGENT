# ⚡ OP-CRYPTO-AGENT ⚡

![Python 3.x](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Zéro Dépendance Crypto](https://img.shields.io/badge/Crypto-Zéro_Dépendance-success?style=for-the-badge&logo=shield)
![CLI Rich](https://img.shields.io/badge/UI-Rich_CLI-ff69b4?style=for-the-badge&logo=terminal)

## 📌 Aperçu du Projet

**OP-CRYPTO-AGENT** est un moteur cryptographique intelligent développé dans le cadre du projet de fin de module en Cryptographie. Sa philosophie est simple : **une implémentation 100% "from scratch"** (zéro librairie externe) couplée à une expérience utilisateur **minimaliste et automatisée**. 

L'utilisateur n'a qu'à fournir son message, l'agent IA se charge de la lourde machinerie mathématique en arrière-plan : génération de nombres premiers sûrs (Miller-Rabin), calculs d'inverses modulaires et processus de chiffrement asymétrique complet pour **RSA** et **ElGamal**.

## ✨ Fonctionnalités Clés

- **Implémentation Mathématique Pure** : Aucun recours à `OpenSSL`, `PyCryptodome` ou `cryptography`.
- **Génération de Nombres Premiers Sûrs** : Implémentation manuelle du test de primalité probabiliste de **Miller-Rabin**.
- **Algorithme d'Euclide Étendu** : Calcul optimisé de l'inverse modulaire $d \equiv e^{-1} \pmod{\phi(n)}$.
- **Exponentiation Rapide** : Algorithme *Square and Multiply* pour des calculs modulaires en $O(\log e)$.
- **Encodage Transparent** : Conversion automatique `Texte (UTF-8)` $\leftrightarrow$ `BigInt`.
- **Interface "Agent IA"** : UI interactive riche (spinners, logs colorés, tableaux) avec la librairie `rich`.

## 🖼️ Démonstration Visuelle

![Demo](.docs/overview.png)
*(Insérez ici une capture d'écran de l'interface CLI en action)*

## 🏗️ Architecture & Stack

Le projet adopte une architecture MVC modulaire avec une séparation stricte des responsabilités (YAGNI / Single Responsibility) :

```text
cryptographie_project/
├── core/                  # Moteur mathématique pur
│   ├── math_utils.py      # Euclide étendu, Exponentiation rapide
│   ├── prime_gen.py       # Génération aléatoire, Miller-Rabin, Primes sûrs
│   └── text_encoder.py    # Conversion transparente String <-> BigInt
├── crypto/                # Logique des protocoles asymétriques
│   ├── rsa.py             # Clés RSA, Chiffrement/Déchiffrement
│   └── elgamal.py         # Clés ElGamal (générateur, clé éphémère k)
├── ui/                    # Interface visuelle isolée
│   └── cli.py             # Expérience "Agent IA" avec rich
├── tests/                 # Suite de validation automatisée
│   └── test_crypto.py
└── main.py                # Point d'entrée orchestrateur
```

## 🚀 Installation & Utilisation

### 1. Cloner le projet
```bash
git clone <votre_lien_git>
cd cryptographie_project
```

### 2. Installer l'unique dépendance UI (Optionnel mais recommandé pour l'esthétique)
```bash
pip install rich
```

### 3. Lancer l'Agent Cryptographique
```bash
python main.py
```
L'interface vous guidera ensuite pour choisir l'algorithme (RSA/ElGamal) et saisir votre message.

## 🧪 Tests et Validation

L'intégrité mathématique de l'outil est prouvée par une suite de tests automatisés (module standard `unittest`). 

Ces tests vérifient :
- L'encodage/décodage UTF-8 parfait.
- La taille stricte des modules générés (ex: 2048 bits forcés).
- L'indistinguabilité (CPA) d'ElGamal avec la clé éphémère.
- L'absence formelle de dépendances cryptographiques tierces (analyse AST).

Pour lancer la suite de validation :
```bash
python -m unittest tests/test_crypto.py -v
```

---

**Réalisé par Yassine Kamouss — Élève Ingénieur en Logiciels et Systèmes Intelligents à la FST de Tanger.**
