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

	# def __repr__(self):
	# 	return f"({self.weight}, {self.character})"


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

	# def __repr__(self):
	# 	return f"({self.weight}, {self.left}, {self.right})"


def construire_feuilles(texte):
	chars = set(texte)
	leaves = [HuffmanLeaf(char, texte.count(char)) for char in chars]
	heapq.heapify(leaves)
	return leaves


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


def encoder_texte(texte):
	feuille = construire_feuilles(texte)
	arbre = construire_arbre_huffman(feuille)
	flux_binaire: str
	...
	return flux_binaire, arbre


def construire_table_de_decodage(arbre_huffman):
	table: dict[str, str] = {}
	...
	return table


def decoder_flux_binaire(flux_binaire, table_de_decodage):
	texte: str
	...
	return texte


def main():
	if len(argv) == 2:
		texte = argv[1]
		flux_binaire, arbre = encoder_texte(texte)
		table_de_decodage = construire_table_de_decodage(arbre)
		print(
			f"Arbre de Huffman : {arbre}\n\n"
			f"Flux binaire encodé : {flux_binaire}\n\n"
			f"Table de décodage : {",".join(f"{code}:{char}" for (code, char) in table_de_decodage.items())}\n"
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


main()
