#!/usr/bin/env python3

"""
JOUR 2 : Manipulation de Données Complexes (JSON-like)
-----------------------------------------------------
OBJECTIFS : 
- Comprendre le fonctionnement des Dictionnaires (Clé: Valeur).
- Apprendre à manipuler des listes de dictionnaires.
- Sécuriser l'extraction de données pour éviter les erreurs de crash.

CONCEPTS CLÉS :
- Méthode .get() pour gérer les données manquantes.
- imbrication de structures (listes dans dictionnaires et vice versa).
- Nettoyage et filtrage de flux de données brutes.
"""


#*?--- Mariage : Dictionnaire + Classe ---

    # On utilise des accolades { }
mon_frigo = { # nom du dictionnaire
    "marque": "Samsung", # clé dans le nom du dictionnaire : valeur dans le nom du dictionnaire
    "temperature": 4,
    "est_allume": False
}
print(mon_frigo["marque"]) # Affiche: Samsung

mon_frigo["temperature"] = 2 # On change la valeur de temperature directement

print(mon_frigo["temperature"]) # Affiche: 2


data_brute = {"id": "TX-99", "montant": 1500, "devise": "EUR"}

class Transaction:
    def __init__(self, infos: dict):
        # On va chercher les infos dans le dictionnaire
        self.id = infos["id"]
        self.montant = infos["montant"]

    def afficher(self):
        print(f"Transaction {self.id} de {self.montant}€")

# On crée l'objet en lui donnant le dictionnaire
t = Transaction(data_brute)
t.afficher()





 #* --- EXERCICE 1 : BAGAGE ---

infos_bagage = {
    "id": 1,
    "poids": 29,
    "destination": "Paris"
}

class Bagage:
    def __init__(self, infos: dict):
        self.id = infos["id"]
        self.poids = infos["poids"]
        self.destination = infos["destination"]

    def verifier(self):
        print(f"Le bagage {self.id} part pour {self.destination} et pèse {self.poids}kg")

i = Bagage(infos_bagage)

i.verifier()





#? --- La "Liste de Dictionnaires ---

# --- LOGIQUE MÉTIER SÉCURISÉE ---
class Bagage:
    def __init__(self, infos : dict):
        """
        CONSTRUCTEUR SÉCURISÉ : 
        On utilise .get() pour éviter les erreurs 'KeyError' si une donnée manque.
        """
        # .get("clé", valeur_par_défaut)
        self.id = infos.get("id", 0) 
        
        # Si "poids" est absent du dictionnaire, self.poids vaudra 0
        self.poids = infos.get("poids", 0) 
        
        # Si "destination" est absente, on met un texte explicite
        self.destination = infos.get("destination", "Inconnue")

    def verifier(self):
        """Méthode de validation avec gestion des valeurs par défaut."""
        if self.poids > 30:
            print(f"ALERTE, le bagage {self.id} est trop élevé ({self.poids}kg)")
        else:
            # Grâce au .get(), cette ligne ne plantera pas même si la destination manquait
            print(f"Le bagage {self.id} de {self.poids}kg est en direction de {self.destination}")

# --- SOURCE DE DONNÉES INCOMPLÈTES (CAS RÉEL) ---
flux_aeroport = [
    {"id": 101, "destination": "Paris"}, # Poids manquant -> deviendra 0
    {"id": 102, "poids": 18},            # Destination manquante -> deviendra "Inconnue"
    {"id": 103, "poids": 35, "destination": "Berlin"} # Complet
]

# --- PIPELINE DE TRAITEMENT ---
for f in flux_aeroport:
    # On crée l'objet : le constructeur fait le ménage dans les données manquantes
    b = Bagage(f)
    
    # On traite l'information sans risque de crash
    b.verifier()






 #* --- EXERCICE 1 ---

flux_pollution = [
    {"ville": "Lyon", "taux": 75},
    {"taux": 75},
    {"ville": "Bordeaux"}
]

class Capteur:
    def __init__(self, infos : dict):
        self.ville = infos.get("ville", "Zone rurale")
        self.taux = infos.get("taux", 0)
    
    def analyser(self):
        if self.taux > 50:
            print(f"DANGER à ville {self.ville} : Pollution élevée {self.taux}")
        else:
            print(f"{self.ville} : Air sain")
        
for f in flux_pollution:
    c = Capteur(f)

    c.analyser()





#* --- EXERCICE 2 AVEC GÉNÉRATION D'UN ID UNIQUE ---

# 1. SOURCE DE DONNÉES (Input)
donnees_brutes = [
    {"modele": "Renault Mast", "km": 45000},
    {"km": 160000},
    {"modele": "Peugeot Box"}
]

# --- LOGIQUE DE TRANSFORMATION (La "Recette") ---
class Vehicule:
    def __init__(self, id, infos: dict):
        """
        Le constructeur sépare l'identifiant technique (id) 
        des données métier (infos).
        """
        # On assigne l'ID généré par la boucle
        self.id = id
        
        # SÉCURITÉ : On utilise .get() pour parer aux données manquantes.
        # Si "modele" n'existe pas dans le dictionnaire, on met une valeur par défaut.
        self.modele = infos.get("modele", "Modèle standard")
        
        # Si "km" est absent, on considère qu'il est à 0 (évite les erreurs de calcul).
        self.km = infos.get("km", 0)

    def verifier_maintenance(self):
        """Moteur de règles : définit si une action est nécessaire."""
        if self.km > 150000:
            # Alerte critique si le seuil est dépassé
            print(f"[URGENT] Véhicule {self.id} ({self.modele}) : Maintenance requise ! ({self.km} km)")
        else:
            # Message de confirmation pour le suivi
            print(f"[OK] Véhicule {self.id} ({self.modele}) : État correct")

# --- EXÉCUTION DU PIPELINE (L'Usine en action) ---

# enumerate() nous permet de créer un ID unique (i) même si la donnée source n'en a pas.
for i, d in enumerate(donnees_brutes):
    # On prépare l'ID (ex: id : 0, id : 1...)
    # On pourrait aussi faire i + 1 pour commencer à 1.
    id_genere = f"id : {i}"

    # INSTANCIATION : On crée l'objet en lui injectant :
    # 1. L'ID calculé (id_genere)
    # 2. Le dictionnaire de données (d)
    v = Vehicule(id_genere, d)
    
    # APPEL DE MÉTHODE : On lance le traitement
    v.verifier_maintenance()
