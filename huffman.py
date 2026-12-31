import heapq
import re
from sys import argv


class HuffmanLeaf:
	"""Classe pour représenter une feuille dans l'arbre de Huffman"""
	
	def __init__(self, character, weight):
		self.character = character
		self.weight = weight

	def __lt__(self, other):
		"""Surcharge de l'opérateur < pour permettre la comparaison avec les nœeuds de l'arbre de Huffman"""
		
		if isinstance(other, (HuffmanLeaf, HuffmanInnerNode)):
			return self.weight < other.weight
		return NotImplemented

	# def __repr__(self):
	# 	return f"({self.weight}, {self.character})"


class HuffmanInnerNode:
	"""Classe pour représenter un nœud interne dans l'arbre de Huffman"""
	
	def __init__(self, left, right):
		self.left = left
		self.right = right

		left_weight  = self.left.weight  if self.left  is not None else 0
		right_weight = self.right.weight if self.right is not None else 0
		self.weight = left_weight + right_weight

	def __lt__(self, other):
		"""Surcharge de l'opérateur < pour permettre la comparaison avec les nœeuds de l'arbre de Huffman"""
		
		if isinstance(other, (HuffmanLeaf, HuffmanInnerNode)):
			return self.weight < other.weight
		return NotImplemented

	# def __repr__(self):
	# 	return f"({self.weight}, {self.left}, {self.right})"


def construire_feuilles(texte):
	"""
	Construit une liste contenant les feuilles de l'arbre de Huffman, à partir de ``texte``, triée selon le poids des nœuds.
	
	Arguments:
	- texte : chaîne de caractère depuis laquelle les nœuds seront construits.
	
	Returns:
	Une liste de feuilles de l'arbre de Huffman correspondant à ``texte`` triée selon le poids (fréquence du caractère) des nœuds.
	"""
	chars = set(texte)
	
	# Construction des feuilles depuis les caractères et leurs fréquences dans le texte
	leaves = [HuffmanLeaf(char, texte.count(char)) for char in chars]
	
	# Tri des feuilles selon la fréquence avec l'opérateur < des nœuds
	heapq.heapify(leaves)
	return leaves


def construire_arbre_huffman(feuilles):
	"""
	Construit l'arbre de Huffman depuis ``feuilles``.
	
	Arguments:
	- feuilles : liste triée de `HuffmanLeaf`.
	
	Returns:
	Un `HuffmanInnerNode` qui la racine de l'arbre de Huffman construit.
	"""
	noeuds = feuilles.copy()
	if not noeuds: return HuffmanInnerNode(None, None)
	if len(noeuds) == 1: return HuffmanInnerNode(noeuds[0], None)

	# Boucle pour regrouper les nœuds de poids le plus faible deux à deux jusqu'à la racine
	while len(noeuds) != 1:
		noeud_1 = heapq.heappop(noeuds)
		noeud_2 = heapq.heappop(noeuds)
		heapq.heappush(noeuds, HuffmanInnerNode(noeud_1, noeud_2))

	return noeuds[0]


def construire_tables(arbre_huffman):
	"""
	Parcourt ``arbre_huffman`` une seule fois (0 à gauche, 1 à droite) pour générer la table d'encodage `{code_binaire: caractère}`, et la table de décodage `{caractère: code_binaire}`.
	
	Arguments:
	- arbre_huffman : `HuffmanInnerNode` qui est la racine de l'arbre de Huffman.
	
	Returns:
	Un tuple contenant la table d'encodage et la table de décodage.
	"""
	table_decodage: dict[str, str] = {}

	def parcourir(noeud, code_actuel):
		if noeud is None:
			return
		# Si c'est une feuille, on enregistre l'association code -> caractère
		if isinstance(noeud, HuffmanLeaf):
			# Cas particulier : un texte composé d'un seul caractère unique
			table_decodage[code_actuel if code_actuel != "" else "0"] = noeud.character
			return
		# 0 à gauche, 1 à droite
		parcourir(noeud.left, code_actuel + "0")
		parcourir(noeud.right, code_actuel + "1")

	parcourir(arbre_huffman, "")
	table_encodage = {char: code for code, char in table_decodage.items()}
	return table_encodage, table_decodage


def ecrire_table_decodage(table_decodage):
	"""
	Renvoie le format textuel de ``table_decodage``.

	Arguments:
	- table_decodage : dictionnaire de la table de décodage.

	Returns:
	Une chaine de caractère représentant le format textuel de la table de décodage.
	"""
	# Gestion spéciale de "," et ":" dans le format de la table de décodage
	return ",".join(
		f"{code}:{char.replace(",", "\\,").replace(":", "\\:")}"
		for (code, char) in table_decodage.items()
	)


def lire_table_decodage(table_decodage_str):
	"""
	Renvoie la table de décodage représentée par le format textuel ``table_decodage_str``.

	Arguments:
	- table_decodage_str : chaine de caractère représentant le format textuel de la table de décodage.

	Returns:
	La table de décodage représenté par le format textuel.
	"""
	# Découpage en utilisant des expressions régulières pour prendre en compte
	# que les "," et ":" qui ne sont pas précédés par "\"
	elements_table_decodage = [
		re.split(r"(?<!\\):", item)
		for item in re.split(r"(?<!\\),", table_decodage_str)
	]
	elements_table_decodage = [
		(code, char.replace("\\,", ",").replace("\\:", ":"))
		for code, char in elements_table_decodage
	]
	return dict(elements_table_decodage)


def encoder_texte(texte):
	"""
	Encode ``texte`` en binaire à l'aide d'une table d'encodage et retourne le flux binaire ainsi que l'arbre.
	
	Arguments:
	- texte : chaîne de caractères à encoder.
	
	Returns:
	Un tuple contenant le flux binaire encodé et l'arbre de Huffman correspondant.
	"""
	if not texte:
		return "", HuffmanInnerNode(None, None)

	feuilles = construire_feuilles(texte)
	arbre = construire_arbre_huffman(feuilles)

	# On récupère la table d'encodage
	table_encodage, _ = construire_tables(arbre)

	# On remplace chaque caractère par son code binaire
	flux_binaire = "".join(table_encodage[char] for char in texte)
	return flux_binaire, arbre


def decoder_flux_binaire(flux_binaire, table_decodage):
	"""
	Lit ``flux_binaire`` bit par bit et reconstruit le texte original grâce à ``table_decodage``.
	
	Arguments:
	- flux_binaire : chaîne de caractères binaire du texte encodé.
	- table_decodage : dictionnaire de décodage sous la forme `{code: caractère}`
	"""
	texte_liste = []
	buffer_code = ""

	# On lit le flux bit par bit jusqu'à reconnaître un code valide
	for bit in flux_binaire:
		buffer_code += bit
		if buffer_code in table_decodage:
			texte_liste.append(table_decodage[buffer_code])
			buffer_code = ""

	return "".join(texte_liste)


def calculer_taux_compression_et_gain(texte, flux_binaire):
	"""
	Calcule le taux de compression et le gain entre ``texte`` et ``flux_binaire``.
	
	Arguments:
	- texte : le texte originale.
	- flux_binaire : le flux binaire encodé.

	Returns:
	Un tuple contenant le taux de compression et le gain.
	"""
	# taille compressée en bits / taille original en bits (encodage UTF-8)
	taux_compression = len(flux_binaire) / (len(texte.encode("utf-8")) * 8)
	gain = 1 - taux_compression
	return taux_compression, gain


def main():
	"""Gère l'interface en ligne de commande pour lancer l'encodage ou le décodage (-d) selon les arguments."""
	
	if len(argv) == 2:
		texte = argv[1]
		flux_binaire, arbre = encoder_texte(texte)
		_, table_decodage = construire_tables(arbre)
		table_decodage_str = ecrire_table_decodage(table_decodage)
		taux_compression, gain = calculer_taux_compression_et_gain(texte, flux_binaire)
		print(
			f"Arbre de Huffman : {arbre}\n\n"
			f"Flux binaire encodé : {flux_binaire}\n\n"
			f"Table de décodage : {table_decodage_str}\n\n"
			f"Taux de compression : {taux_compression:.1%}  Gain : {gain:.1%}\n"
		)
	
	elif len(argv) == 4 and argv[1] == "-d":
		flux_binaire = argv[2]
		table_decodage_str = argv[3]
		table_decodage = lire_table_decodage(table_decodage_str)
		texte = decoder_flux_binaire(flux_binaire, table_decodage)
		print(
			f"Texte décodé : {texte}\n"
		)
	
	else:
		print(
			"Usage: huffman.py    TEXTE_A_ENCODER\n"
			"       huffman.py -d FLUX_BINAIRE_A_DECODER TABLE_DE_DECODAGE\n"
		)
		exit(1)


# Executer main seulement si le fichier est exécuté en ligne de commande
if __name__ == "__main__":
	main()
