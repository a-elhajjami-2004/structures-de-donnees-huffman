import tkinter as tk
from tkinter import messagebox
from huffman import (
    encoder_texte,
    construire_table_de_decodage,
    decoder_flux_binaire,
)


def action_encoder():
    texte = entree_texte.get("1.0", tk.END).strip()
    if not texte:
        messagebox.showwarning("Attention", "Veuillez saisir un texte à encoder.")
        return

    flux_binaire, arbre = encoder_texte(texte)
    table = construire_table_de_decodage(arbre)
    table_str = ",".join(f"{code}:{char}" for code, char in table.items())

    # Affichage du flux binaire
    zone_binaire.delete("1.0", tk.END)
    zone_binaire.insert(tk.END, flux_binaire)

    # Affichage de la table de décodage
    zone_table.delete("1.0", tk.END)
    zone_table.insert(tk.END, table_str)

    # Calcul du taux de compression (8 bits par caractère en ASCII)
    taille_orig = len(texte) * 8
    taille_comp = len(flux_binaire)
    taux = taille_comp / taille_orig if taille_orig > 0 else 0
    gain = (1 - taux) * 100

    label_stats.config(
        text=f"Original : {taille_orig} bits | Compressé : {taille_comp} bits | "
             f"Taux : {taux:.2f} | Gain : {gain:.1f} %"
    )


def action_decoder():
    flux_binaire = zone_binaire.get("1.0", tk.END).strip()
    table_str = zone_table.get("1.0", tk.END).strip()

    if not flux_binaire or not table_str:
        messagebox.showwarning(
            "Attention", "Veuillez fournir le flux binaire et la table de décodage."
        )
        return

    try:
        table = dict(item.split(":") for item in table_str.split(","))
        texte_decode = decoder_flux_binaire(flux_binaire, table)
        entree_texte.delete("1.0", tk.END)
        entree_texte.insert(tk.END, texte_decode)
        label_stats.config(text="Décodage terminé avec succès !")
    except Exception as e:
        messagebox.showerror("Erreur", f"Impossible de décoder : {e}")


def action_effacer():
    entree_texte.delete("1.0", tk.END)
    zone_binaire.delete("1.0", tk.END)
    zone_table.delete("1.0", tk.END)
    label_stats.config(text="")


# --- Création de la fenêtre principale ---
fenetre = tk.Tk()
fenetre.title("Codage de Huffman — Interface Graphique")
fenetre.geometry("620x520")
fenetre.configure(padx=20, pady=15)

# Zone texte original
tk.Label(fenetre, text="Texte original :", font=("Arial", 10, "bold")).pack(anchor="w")
entree_texte = tk.Text(fenetre, height=4, width=70)
entree_texte.pack(pady=(0, 10))

# Boutons
cadre_boutons = tk.Frame(fenetre)
cadre_boutons.pack(pady=5)

tk.Button(cadre_boutons, text="Encoder", command=action_encoder, bg="#4CAF50", fg="white", width=12).pack(side=tk.LEFT, padx=5)
tk.Button(cadre_boutons, text="Décoder", command=action_decoder, bg="#2196F3", fg="white", width=12).pack(side=tk.LEFT, padx=5)
tk.Button(cadre_boutons, text="Effacer", command=action_effacer, width=12).pack(side=tk.LEFT, padx=5)

# Zone flux binaire
tk.Label(fenetre, text="Flux binaire encodé :", font=("Arial", 10, "bold")).pack(anchor="w", pady=(10, 0))
zone_binaire = tk.Text(fenetre, height=4, width=70)
zone_binaire.pack(pady=(0, 10))

# Zone table de décodage
tk.Label(fenetre, text="Table de décodage (code:caractère,...) :", font=("Arial", 10, "bold")).pack(anchor="w")
zone_table = tk.Text(fenetre, height=4, width=70)
zone_table.pack(pady=(0, 10))

# Statistiques de compression
label_stats = tk.Label(fenetre, text="", font=("Arial", 10), fg="#333333")
label_stats.pack(pady=10)

fenetre.mainloop()