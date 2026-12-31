import heapq
from sys import argv


class HuffmanLeaf:
	def __init__(self, character, weight):
		self.character = character
		self.weight = weight

	def __lt__(self, other):
		if isinstance(other, (HuffmanLeaf, HuffmanInnerNode)):
			return self.weight < other.weight
		return NotImplemented

	def __repr__(self):
		return f"({self.weight}, {repr(self.character)})"

class HuffmanInnerNode:
	def __init__(self, left, right):
		self.left = left
		self.right = right

		left_weight  = self.left.weight  if self.left  is not None else 0
		right_weight = self.right.weight if self.right is not None else 0
		self.weight = left_weight + right_weight

	def __lt__(self, other):
		if isinstance(other, (HuffmanLeaf, HuffmanInnerNode)):
			return self.weight < other.weight
		return NotImplemented

	def __repr__(self):
		return f"({self.weight}, {self.left}, {self.right})"


def construire_feuilles(texte):
	chars = set(texte)
	leaves = [HuffmanLeaf(char, texte.count(char)) for char in chars]
	heapq.heapify(leaves)
	return leaves

"""Fusionne progressivement les deux nœuds de plus faible poids jusqu'à obtenir la racine de l'arbre de Huffman."""
def construire_arbre_huffman(feuilles):
	noeuds = feuilles.copy()
	if not noeuds: return HuffmanInnerNode(None, None)

	while len(noeuds) != 1:
		noeud_1 = noeud_2 = None
		try:
			noeud_1 = heapq.heappop(noeuds)
			noeud_2 = heapq.heappop(noeuds)
		except IndexError:
			if noeud_2 is None: return HuffmanInnerNode(noeud_1, None)

		heapq.heappush(noeuds, HuffmanInnerNode(noeud_1, noeud_2))

	return noeuds[0]

"""Parcourt l'arbre une seule fois (0 à gauche, 1 à droite) pour générer le dictionnaire {code_binaire: caractère}."""
def construire_table_de_decodage(arbre_huffman):
	table: dict[str, str] = {}

	def parcourir(noeud, code_actuel):
		if noeud is None:
			return
		# Si c'est une feuille, on enregistre l'association code -> caractère
		if isinstance(noeud, HuffmanLeaf):
			# Cas particulier : un texte composé d'un seul caractère unique
			table[code_actuel if code_actuel != "" else "0"] = noeud.character
			return
		# 0 à gauche, 1 à droite
		parcourir(noeud.left, code_actuel + "0")
		parcourir(noeud.right, code_actuel + "1")

	parcourir(arbre_huffman, "")
	return table
"""Encode le texte en binaire à l'aide d'une table inversée {caractère: code} et retourne le flux binaire ainsi que l'arbre."""

def encoder_texte(texte):
	if not texte:
		return "", HuffmanInnerNode(None, None)

	feuilles = construire_feuilles(texte)
	arbre = construire_arbre_huffman(feuilles)

	# On récupère la table {code: char} et on l'inverse pour avoir {char: code}
	table_decodage = construire_table_de_decodage(arbre)
	table_encodage = {char: code for code, char in table_decodage.items()}

	# On remplace chaque caractère par son code binaire
	flux_binaire = "".join(table_encodage[char] for char in texte)
	return flux_binaire, arbre
"""Lit le flux binaire bit par bit et reconstruit le texte original grâce à la table de décodage."""

def decoder_flux_binaire(flux_binaire, table_de_decodage):
	texte_liste = []
	buffer_code = ""

	# On lit le flux bit par bit jusqu'à reconnaître un code valide
	for bit in flux_binaire:
		buffer_code += bit
		if buffer_code in table_de_decodage:
			texte_liste.append(table_de_decodage[buffer_code])
			buffer_code = ""

	return "".join(texte_liste)

"""Gère l'interface en ligne de commande pour lancer l'encodage ou le décodage (-d) selon les arguments."""
def main():
	if len(argv) == 2:
		texte = argv[1]
		flux_binaire, arbre = encoder_texte(texte)
		table_de_decodage = construire_table_de_decodage(arbre)
		table_str = ",".join(f"{code}:{char}" for (code, char) in table_de_decodage.items())
		print(
			f"Arbre de Huffman : {arbre}\n\n"
			f"Flux binaire encodé : {flux_binaire}\n\n"
			f"Table de décodage : {table_str}\n"
		)
	
	elif len(argv) == 4 and argv[1] == "-d":
		flux_binaire = argv[2]
		table_de_decodage_str = argv[3]
		table_de_decodage = dict(item.split(":") for item in table_de_decodage_str.split(","))
		texte = decoder_flux_binaire(flux_binaire, table_de_decodage)
		print(
			f"Texte décodé : {texte}\n"
		)
	
	else:
		print(
			"Usage: huffman.py    TEXTE_A_ENCODER\n"
			"       huffman.py -d FLUX_BINAIRE_A_DECODER TABLE_DE_DECODAGE\n"
		)
		exit(1)


if __name__ == "__main__":
	main()