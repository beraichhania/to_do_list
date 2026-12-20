taches = [ {"texte" : "Coder le portfolio", "etat" : False},
           {"texte" : "Trouver des idées de projets", "etat" : True}]

def afficher(taches):
    for i in range (len(taches)):
        numero = i + 1
        if taches[i]["etat"] == True :
            print(numero,  " : [X]", taches[i]["texte"])
        else :
            print(numero, " : [ ]", taches[i]["texte"])

afficher(taches)

def ajouter(taches):
    nom_tache = input("Nom de la tache :")
    nv_tache = {"texte" : nom_tache, "etat" : False}
    taches.append(nv_tache)

def marquer_faite(taches):
    numero_demande = int(input("Numéro de la tache : "))
    numero = numero_demande - 1
    taches[numero]['etat'] = True



def supprimer(taches) :
    numero_demande = int(input("Numéro de la tache à supprimer : "))
    numero = numero_demande - 1
    if 0<= numero < len(taches) :
        taches.pop(numero)
    else :
        print("Numéro non valide")

