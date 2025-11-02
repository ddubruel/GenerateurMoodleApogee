from io import TextIOWrapper
import csv

def chargeFichierCsv(nomFichier) :
    # Liste pour stocker les lignes
    lignes: list[list[str]] = []
    # ouverture
    fichier : TextIOWrapper = open(nomFichier, "r", encoding="utf-8")
    fichier = open(nomFichier, "r", encoding="utf-8")
    # lecture
    reader = csv.reader(fichier)
    for ligne in reader:
        lignes.append(ligne)  # Ajouter chaque ligne à la liste
    fichier.close()    #fermeture. 
    return lignes

# ECRITURE CSV :


#         # Ligne d’en-tête EXACTE du fichier Ok.txt
#         
def ecritFichierCsv (nomFichier,data : list[list[str]]) :
    # UTF-8 avec BOM => important pour que Excel & Moodle reconnaissent l'encodage
    # sinon le moodle écrit par ce code n'est pas reconnu par le code de placement
    #
    fichier = open(nomFichier, "w", encoding="utf-8-sig", newline="") # Ouverture

    # Attention code le plus simple,  attention au premier caractère de la 1ere ligne
    writer = csv.writer(fichier)  
    for ligne in data:          # Écriture 
        writer.writerow(ligne)
    fichier.close()                # Fermeture    
    print(f"Ecriture du fichier {nomFichier}")
    
