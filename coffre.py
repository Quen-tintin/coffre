"""
Coffre : le secret n'est PAS dans ce fichier.

Un code lisible ne peut rien cacher (encodage, chiffrement, clé embarquée :
tout se défait par ingénierie inverse). Ce fichier ne contient donc que
l'empreinte Argon2id du secret. La sécurité repose sur :
  1. l'entropie du secret : phrase de 6 mots tirés avec `secrets` dans la
     liste EFF long (7 776 mots) -> 6 x log2(7776) ≈ 77,5 bits ;
  2. le coût de chaque essai : Argon2id (memory-hard, sel aléatoire de
     16 octets, m=64 Mio, t=3, p=4 -> paramètres recommandés par l'OWASP),
     qui rend le brute-force GPU/ASIC très coûteux.
Le secret en clair n'existe ni dans le repo, ni dans l'historique git, ni
dans les logs.
"""

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError

# Format PHC : algo, version, paramètres de coût, sel et empreinte.
STORED_HASH = (
    "$argon2id$v=19$m=65536,t=3,p=4$8WnJIenmICDQrXE+Dx6xPg"
    "$swVuI0ygIjnCMsQ2R1tFi2AJ/M/d8URPTBnkNThesDE"
)

_ph = PasswordHasher()


def check_secret(candidate: str) -> bool:
    """Renvoie True si `candidate` est le secret, sans jamais le stocker."""
    try:
        return _ph.verify(STORED_HASH, candidate)
    except (VerificationError, InvalidHashError):
        return False


if __name__ == "__main__":
    import getpass

    guess = getpass.getpass("Phrase secrète : ")  # pas d'écho, pas de log
    print("Ouvert" if check_secret(guess) else "Raté")
