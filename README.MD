# Projet Structures de données : Encodage de Huffman
# Compression de données — Codage de Huffman

Implémentation en Python de l'algorithme de **codage de Huffman** réalisée dans le cadre du projet de fin de module *Structures de Données* (ENSET Mohammedia — Prof. RETAL Sara).

Le programme permet d'encoder un texte en binaire en attribuant les codes les plus courts aux caractères les plus fréquents, puis de le décoder à l'aide de la table de correspondance générée.

## Fonctionnalités

- **Analyse des fréquences** des caractères présents dans le texte.
- **Construction de l'arbre de Huffman** à l'aide d'une file de priorité (*min-heap* via `heapq`).
- **Génération des codes binaires** en un seul parcours de l'arbre (`0` à gauche, `1` à droite).
- **Encodage optimisé** via un dictionnaire `{caractère: code}` pour éviter de reparcourir l'arbre à chaque lettre.
- **Décodage** du flux binaire bit par bit à partir de la table de décodage.
- Gestion des caractères spéciaux (espaces, ponctuations) et des cas particuliers (texte vide ou composé d'un seul caractère unique).

## Prérequis

- Python 3.x (aucune bibliothèque externe requise, seul le module standard `heapq` est utilisé).

## Utilisation

### 1. Encoder un texte

```bash
python huffman.py "votre texte ici"
```

**Sortie :**
- L'arbre de Huffman généré
- Le flux binaire encodé
- La table de décodage au format `code:caractère,...`

### 2. Décoder un flux binaire

```bash
python huffman.py -d "FLUX_BINAIRE" "TABLE_DE_DECODAGE"
```

**Exemple :**
```bash
python huffman.py "barbapapa"
# Récupérez le flux binaire et la table affichés, puis :
python huffman.py -d "10011110011001100" "0:a,10:b,110:p,111:r"
```

## Architecture du code

| Élément | Rôle |
| :--- | :--- |
| `HuffmanLeaf` | Représente une feuille contenant un caractère et sa fréquence (`weight`). |
| `HuffmanInnerNode` | Représente un nœud interne reliant deux sous-arbres. |
| `construire_feuilles()` | Calcule les fréquences et crée le *min-heap* de feuilles. |
| `construire_arbre_huffman()` | Fusionne les nœuds de plus faible poids jusqu'à obtenir la racine. |
| `construire_table_de_decodage()` | Parcourt l'arbre une seule fois pour produire `{code: caractère}`. |
| `encoder_texte()` | Encode le texte en binaire grâce à la table inversée `{caractère: code}`. |
| `decoder_flux_binaire()` | Reconstruit le texte original bit par bit à partir du flux binaire. |

## Auteurs

- TIEMTORE Djelika
- EL HAJJAMI Adam


## Références

- Documentation officielle Python — Module `heapq` : https://docs.python.org/3/library/heapq.html
- Google Gemini https://gemini.google.com/