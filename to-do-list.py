import tkinter as tk

taches = [
    {"texte": "Coder le portfolio", "etat": False},
    {"texte": "Trouver des idées de projets", "etat": True}
]

# --- Style ---
FOND = "#003049"
FOND2 = "#bde0fe"
PRINCIPAL = "#219ebc"
BOUTON_TITRE = "#caf0f8"
SUPPRIMER = "#e63946"
TEXTE = "#001219"
POLICE = ("Helvetica Neue", 11)
POLICE_TITRE = ("Helvetica Neue", 16, "bold")


def rafraichir():
    """Met à jour l'affichage : vide la liste à l'écran, puis la remplit avec les tâches."""
    liste.delete(0, tk.END)
    for tache in taches:
        if tache["etat"]:
            liste.insert(tk.END, "[X] " + tache["texte"])
        else:
            liste.insert(tk.END, "[ ] " + tache["texte"])


def ajouter():
    texte = champ.get()
    if texte != "":
        taches.append({"texte": texte, "etat": False})
        champ.delete(0, tk.END)
        rafraichir()


def marquer_faite():
    selection = liste.curselection()
    if selection:
        position = selection[0]
        taches[position]["etat"] = True
        rafraichir()


def supprimer():
    selection = liste.curselection()
    if selection:
        position = selection[0]
        taches.pop(position)
        rafraichir()


# --- La fenêtre ---
fenetre = tk.Tk()
fenetre.title("Ma to-do-list")
fenetre.configure(bg=FOND, padx=20, pady=20)

# Le titre
titre = tk.Label(fenetre, text="Ma to-do list", bg=FOND, fg=BOUTON_TITRE, font=POLICE_TITRE)
titre.pack(pady=(0, 15))

# Afficher la liste des tâches
liste = tk.Listbox(
    fenetre,
    font=POLICE,
    bg=FOND2,
    fg=TEXTE,
    selectbackground=PRINCIPAL,
    selectforeground="white",
    width=35,
    height=10,
    bd=0,
    highlightthickness=0
)
liste.pack(pady=(0, 15))

# Créer un cadre pour le champ et le bouton
cadre = tk.Frame(fenetre, bg=FOND)
cadre.pack(pady=(0, 15))

# Créer un champ pour taper
champ = tk.Entry(cadre, font=POLICE, bg=FOND2, fg=TEXTE, width=22, bd=0)
champ.pack(side=tk.LEFT, ipady=5, padx=(0, 8))

# Créer un bouton pour ajouter une tâche
bouton_ajouter = tk.Button(
    cadre,
    text="Ajouter",
    command=ajouter,
    bg=PRINCIPAL,
    fg="white",
    font=POLICE,
    bd=0,
    padx=10,
    pady=4
)
bouton_ajouter.pack(side=tk.LEFT)

# Créer un bouton fait
bouton_fait = tk.Button(
    fenetre,
    text="Marquer comme faite",
    command=marquer_faite,
    bg=BOUTON_TITRE,
    fg=TEXTE,
    font=POLICE,
    bd=0,
    width=25,
    pady=5
)
bouton_fait.pack(pady=(0, 8))

# Créer un bouton pour supprimer
bouton_supprimer = tk.Button(
    fenetre,
    text="Supprimer la tâche",
    command=supprimer,
    bg=SUPPRIMER,
    fg="white",
    font=POLICE,
    bd=0,
    width=25,
    pady=5
)
bouton_supprimer.pack()

rafraichir()  # Affiche les tâches de départ

fenetre.mainloop()
