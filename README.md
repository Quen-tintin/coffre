# coffre

Petit défi sécu : un mot secret est « caché » dans ce repo. À vous de le trouver.

## L'idée

Si le code est lisible, on ne peut rien y cacher pour de vrai. Encodage, chiffrement, clé planquée dans le code : avec un peu de reverse, tout se retrouve.

Donc ce repo **ne contient pas le secret**, seulement son empreinte. Le repo est même public exprès : la sécurité ne repose pas sur le fait que le code soit caché (principe de Kerckhoffs).

## Ce qui protège le secret

| Brique | Choix | Pourquoi |
|---|---|---|
| Le secret | Phrase de 6 mots tirés avec `secrets` dans la liste EFF long (7 776 mots) | 6 × log2(7776) ≈ **77,5 bits** d'entropie. Un seul mot tomberait en quelques secondes avec un dictionnaire. |
| L'empreinte | **Argon2id**, sel aléatoire de 16 octets, m = 64 Mio, t = 3, p = 4 | Hash lent et gourmand en mémoire (paramètres recommandés par l'OWASP) : chaque essai coûte cher, même sur GPU/ASIC. |
| Le stockage | Uniquement l'empreinte au format PHC dans `coffre.py` | Le secret en clair n'est ni dans le repo, ni dans l'historique git, ni dans les logs. |

Ordre de grandeur : ~2×10²³ combinaisons. Même à un million d'essais Argon2id par seconde (très optimiste), il faudrait des milliards d'années pour tout tester.

## Tester

```bash
git clone https://github.com/Quen-tintin/coffre.git
cd coffre
pip install -r requirements.txt
python coffre.py
```

Le script demande la phrase sans l'afficher et répond `Ouvert` ou `Raté`.

## Preuve

La phrase sera donnée à la fin du jeu : `check_secret(phrase)` renverra `True`, ce qui prouve que l'empreinte correspond bien à un vrai secret.
