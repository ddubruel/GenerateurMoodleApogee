from faker import Faker
from random import randint
import unicodedata  # pour rétirer les accents d'une chaine de caractères.
import csv

from typing import Tuple 
 
from app.utils.UI_definition_fichiers_v2 import definitRemplissage
from app.utils.gestionFichier import chargeFichierCsv
# 2 fonctions pour le pb de l'entete.
from app.utils.gestionFichier import ecritFichierCsv
#from app.utils.gestionFichier import ecritFichierCsvIdemApogee
    


def position_champ(nom_champ: str , liste : list[str]) -> int:
    """Retourne l'index du champ dans la liste"""
    return liste.index(nom_champ)

def retourneValeurTupleDansListe (code :str ,param : list[tuple[str,str]]) -> str :
    for c,v  in param:
        if c==code :
            return v
    return ""
        
def compteEtudiants(choixAmphi):
    nb_data : int = 0
    for k in range(len(choixAmphi)):
        nb_data=nb_data+choixAmphi[k][1]
    return nb_data

def genereNmrEtudiant():
    """renvoie un nombre aléatoire de 8 chiffres commençant par 22"""
    return  22*10**6 + randint(10**5,3*10**5)

def genereListeNbAleatoire(nbTirage) :
    ensemble : set[int] =set()
    while len(ensemble) < nbTirage :
        ensemble.add( genereNmrEtudiant() )
    resultat :list[int] = [0]*nbTirage
    for k,element in enumerate(ensemble) :
        resultat[k]=element
    return resultat
    

def genereNomPrenom(nb: int, pays="fr_FR") -> list[Tuple[str, str]]:
    """génère une liste de nb tuples (nom, prénom) sans champs vides,
    reconstitution du nom mot par mot  en regroupant les particules et espaces1"""
    fake = Faker(pays)    
    resultat: list[Tuple[str, str]] = []
    k = 0
    while k < nb :   # parce que Faker peut renvoyer des chaines vides.
        ch = fake.name()
        L = ch.split()

        if len(L) >= 2:        # on ne garde que "Prénom Nom..."
            prenom = L[0]
            nom = L[1]         # on commence avec le 2e mot

            if len(L) > 2: # cas d'un nom composé
                for i in range(2, len(L)):
                    nom = nom + " " + L[i]

            resultat.append((nom.upper(), prenom.upper()))
            k += 1             # on valide l'enregistrement

    return resultat

 
def remplissageApogee( choixAmphi : list[tuple[str, int, str]] ,
                       parametres : list[tuple[str, str]],
                       listeNomPrenom : list[Tuple[str, str]],
                       listNmrEtu : list[int]                 )  -> list[list[str]] :
    colonnesApogee = [
        "DAT_DEB_PES",
        "DHH_DEB_PES",
        "DMM_DEB_PES",
        "COD_EPR",
        "HEURE_DEBUT",
        "COD_PES",
        "LIB_EPR",
        "HEURE_FIN",
        "DUREE_EXA",
        "LIB_TYP_EXE_EPR",
        "COD_SAL",
        "GROUPE_IND",
        "LIB_GPE",
        "LIB_SAL",
        "COD_BAT",
        "LIB_BAT",
        "NUM_PLC_AFF_PSI",
        "LIB_NOM_PAT_IND",
        "LIB_PR1_IND",
        "COD_ETU",
        "C_CPT_IND",
        "C_COD_ANU",
        "C_CPT_EPR"
    ]
    resultat : list[list[str]] = [colonnesApogee] # entete
        
    ligne : list [str]=[]
    decalage : int = 0 
    for LIB_SAL,nbEtuDansAmphi,COD_SAL in choixAmphi :
        for k in range(decalage,nbEtuDansAmphi+decalage):
            nom,prenom = listeNomPrenom[k]
            nmrEtudiant = listNmrEtu[k]
            ligne : list[str] = []
            ligne.append( retourneValeurTupleDansListe('DAT_DEB_PES',parametres) )
            ligne.append( '14')
            ligne.append( '30' )
            ligne.append( retourneValeurTupleDansListe('COD_EPR',parametres))
            ligne.append( retourneValeurTupleDansListe('HEURE_DEBUT',parametres))
            ligne.append( '446515')
            ligne.append( retourneValeurTupleDansListe('LIB_EPR',parametres) )
            ligne.append( '24h00')
            ligne.append( retourneValeurTupleDansListe('DUREE_EXA',parametres) )
            ligne.append( '')
            ligne.append( COD_SAL)
            ligne.append( '0')
            ligne.append( '')
            ligne.append( LIB_SAL)
            ligne.append( 'SPRINCIPAL')
            ligne.append( 'VALROSE')
            ligne.append( k+1)
            ligne.append( nom)
            ligne.append( prenom)
            ligne.append( str(nmrEtudiant))
            ligne.append( nbEtuDansAmphi)
            ligne.append( retourneValeurTupleDansListe('C_COD_ANU',parametres))
            ligne.append( '1')
            resultat.append(ligne)
        decalage=decalage+nbEtuDansAmphi
    return resultat

def retirer_accents(txt: str) -> str:
    resultat = ""
    for c in unicodedata.normalize('NFD', txt):
        if unicodedata.category(c) != 'Mn':   # Mn = marque d'accent
            resultat += c
    return resultat


def remplissageMoodle( listeNomPrenom : list[Tuple[str, str]],
                       listNmrEtu : list[int]                 )  -> list[list[str]] :
    colonneMoodle = ["Prénom","Nom de famille","Numéro d’identification","Adresse de courriel","Groupes"]
    resultat : list[list[str]] = [colonneMoodle] # entete
    
    nb : int =len(listeNomPrenom)
 
    for k, (nom,prenom) in enumerate(listeNomPrenom)  :            
            nmrEtudiant = listNmrEtu[k]
            
            NOM    = retirer_accents(  nom.replace(" ","-").lower() )
            PRENOM = retirer_accents( prenom.replace(" ","-").lower() )
            courriel=f"{PRENOM}.{NOM}@unice.fr"
            
            ligne : list[str] = []
            ligne.append( prenom )
            ligne.append( nom )
            ligne.append( nmrEtudiant  )
            ligne.append( courriel )
            ligne.append( "G"+str(k%10) ) # on crée 10 groupes Moodle arbitraires
            
            resultat.append(ligne)        
    return resultat    





if __name__=='__main__' :
    print("Exécution à l'intérieur du module.")
    choixAmphi: list[tuple[str, int, str]]
    parametres: list[tuple[str, str]]
    choixAmphi, parametres, nb_tiers_temps = definitRemplissage()
     
    
    print(f"Il y a  {compteEtudiants(choixAmphi)} étudiant(e)s, dans"
          f" la liste principale Moodle ou Apogee.\n"
          f" Et un fichier Moodle contenant {nb_tiers_temps} étudiant(e)s tiers temps.")
    #print(genereNomPrenom(100))
    nb_etudiantTotal : int = compteEtudiants(choixAmphi)
    listeNomPrenom : list[Tuple[str, str]] =  genereNomPrenom(nb_etudiantTotal, pays = 'fr_FR')        
    listNmrEtu : list[int] = genereListeNbAleatoire(nb_etudiantTotal)
    
    listeNomPrenomTt : list[Tuple[str, str]] =  genereNomPrenom( nb_tiers_temps , pays='es_ES')        
    listNmrEtuTt : list[int] = genereListeNbAleatoire(10)
    
    # creation des fichiers de sortie 
    apogee=remplissageApogee( choixAmphi, parametres, listeNomPrenom, listNmrEtu)
    
    moodle = remplissageMoodle(  listeNomPrenom, listNmrEtu)
    
    moodleTt =  remplissageMoodle( listeNomPrenomTt, listNmrEtuTt)
     
    
    nb_amph = len(choixAmphi)
    ecritFichierCsv(f"Apogee_{nb_etudiantTotal}_etu_{nb_amph}_amphis.csv",apogee )
    ecritFichierCsv(f"Moodle_{nb_etudiantTotal}_etu.csv",moodle )
    ecritFichierCsv(f"MoodleTiersTemps_{nb_tiers_temps}_etu.csv",moodleTt )