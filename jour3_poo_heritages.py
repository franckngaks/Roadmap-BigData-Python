#!/usr/bin/env python3

"""
JOUR 3 : Programmation Orientée Objet (POO) - Fondations
--------------------------------------------------------
OBJECTIFS : 
- Passer de la donnée brute (dictionnaires) à la donnée intelligente (objets).
- Structurer le code pour qu'il soit réutilisable, robuste et évolutif.
- Apprendre à gérer des spécialisations de données au sein d'un même flux.

CONCEPTS CLÉS :
- Encapsulation : Regrouper données (attributs) et logique (méthodes) dans une classe.
- Héritage : Créer des classes filles qui récupèrent les capacités d'une classe parente.
- Override (Redéfinition) : Modifier le comportement d'une méthode pour l'adapter à un cas précis.
- super() : Appeler et étendre les fonctionnalités de la classe parente sans les réécrire.
- Polymorphisme : Manipuler une collection d'objets différents via une interface commune.
"""

#? --- L'HÉRITAGE ---

# La classe parente (la base)
class Vehicule:
    def __init__(self, modele):
        self.modele = modele
    
    def klaxonner(self):
        print("Bip bip !")

# La classe fille (l'héritière)
class Camion(Vehicule): 
    def klaxonner(self): # On "écrase" la méthode pour la changer
        print("POUÊÊÊÊT !")

"""
Quand une classe fille veut utiliser le constructeur de son parent 
(pour ne pas recopier self.modele = modele), on utilise super().__init__()
"""
class Camion(Vehicule):
    def __init__(self, modele, tonnage):
        # On demande au parent de gérer le 'modele'
        super().__init__(modele) 
        # On gère le 'tonnage' nous-mêmes
        self.tonnage = tonnage





 #* --- EXERCICE 1 ---

 # 1. SOURCE DE DONNÉES (Input)
donnees_brutes = [
    {"modele": "Renault Mast", "km": 45000},
    {"km": 160000},
    {"modele": "Peugeot Box"}
]

class Vehicule:
    def __init__(self, id, infos: dict):
        """
        Le constructeur sépare l'identifiant technique (id) 
        des données métier (infos).
        """
        self.id = id
        self.modele = infos.get("modele", "Modèle standard")
        self.km = infos.get("km", 0)

    def verifier_maintenance(self):
        """Moteur de règles : définit si une action est nécessaire."""
        if self.km > 150000:
            print(f"[URGENT] Véhicule {self.id} ({self.modele}) : Maintenance requise ! ({self.km} km)")
        else:
            print(f"[OK] Véhicule {self.id} ({self.modele}) : État correct")

for i, d in enumerate(donnees_brutes):
    id_genere = f"id : {i}"

    v = Vehicule(id_genere, d)
    v.verifier_maintenance()

# La classe Camion hérite de Vehicule (indiqué par les parenthèses)
class Camion(Vehicule):

    # --- L'OVERRIDE (Redéfinition) ---
    # On définit une méthode avec EXACTEMENT le même nom que chez le parent.
    # Python utilisera cette version prioritairement pour tous les objets 'Camion'.
    def verifier_maintenance(self):
        # On applique la règle métier spécifique aux poids lourds (80k au lieu de 150k)
        if self.km > 80000 :
            print(f"[URGENT CAMION] Maintenance obligatoire pour {self.id} ({self.modele})")
        else:
            print(f"[OK CAMION] État correct")

# --- POURQUOI L'ABSENCE DE __init__ ? ---
# Comme Camion n'a pas besoin de stocker de nouvelles données spécifiques
# (il utilise les mêmes : id, modele, km), il "hérite" automatiquement 
# du constructeur de Vehicule. Python va chercher le __init__ du parent tout seul.

infos = {"modele": "Volvo FMX", "km": 90000} 

# On crée l'objet Camion : il utilise le __init__ de Vehicule pour ranger les infos
mon_camion = Camion("ID-99", infos)

# Ici, Python exécute la version "écrasée" (Override) de la méthode
mon_camion.verifier_maintenance()





 #* --- EXERCICE 2 (UTILISER super()) ---

class Camion(Vehicule):
    def __init__(self, id, infos, tonnage):
        # 1. On délègue la partie commune au parent (id, modele, km)
        super().__init__(id, infos)
        
        # 2. On gère la spécificité du Camion (le tonnage)
        self.tonnage = tonnage
    
    def verifier_maintenance(self):
        # 3. OVERRIDE : On définit une nouvelle logique propre au Camion
        if self.tonnage > 3000:
            # On accède à self.modele qui a été créé par super().__init__ !
            print(f"[ATTENTION], le camion {self.modele} de {self.tonnage} tonnes est au dessus...")
        else:
            print(f"Stockage de poids autorisé")

# Donnée source brute
stockage_poids = {"tonnage": 4000}

# 4. EXTRACTION : On extrait la valeur numérique du dictionnaire
# pour ne pas envoyer le dictionnaire entier dans un champ qui attend un nombre.
poids = Camion("ID-100", infos, stockage_poids.get("tonnage"))

poids.verifier_maintenance()





 #* --- EXERCICE 3 (POLYMORPHISME)---

# --- 1. CRÉATION DU "PARKING" (La Collection) ---
# Ici, tu ne stockes plus des données brutes (dictionnaires), 
# mais des objets réels et vivants.
flotte_mixte = [
    # Cet objet est un 'Vehicule' : il suit les règles de base.
    Vehicule("ID-01", {"modele": "clio", "km": 1000000}), 
    
    # Cet objet est un 'Camion' : il possède ses propres règles (tonnage).
    Camion("ID-02", {"modele": "Volvo"}, 3000)
]

# --- 2. LA BOUCLE DE TRAITEMENT ---
# On parcourt la liste d'objets.
for vehicule in flotte_mixte:

    # --- 3. LE POLYMORPHISME (La Magie) ---
    # C'est la ligne la plus puissante. 
    # Python regarde l'objet 'vehicule' et se demande : "C'est quoi ?"
    
    # Tour 1 : C'est un Vehicule -> Il lance la vérification KM (150k).
    # Tour 2 : C'est un Camion -> Il lance la vérification TONNAGE.
    
    vehicule.verifier_maintenance()





#* --- EXERCICE 4 ---
# --- 1. CLASSE PARENTE (La Base) ---
class Employe:
    def __init__(self, infos : dict):
        # Sécurisation : on extrait les données du dictionnaire
        self.nom = infos.get("nom", "Aucun nom trouvé")
        self.salaire_base = infos.get("salaire_base", 0)
    
    def calculer_paye(self):
        # Règle de base pour tous les employés
        print(f"[Employé] {self.nom} : {self.salaire_base}€")

# --- 2. CLASSE FILLE (La Spécialisation) ---
class DataScientist(Employe):
    def __init__(self, infos, prime):
        # On passe le dictionnaire au parent pour qu'il gère le nom et le salaire
        super().__init__(infos)
        # On gère la prime localement car c'est spécifique au DataScientist
        self.prime = prime

    def calculer_paye(self):      
        # OVERRIDE : On remplace la méthode du parent par une version plus complexe
        total = self.salaire_base + self.prime
        print(f"[DataScientist] {self.nom} : {total}€ (prime incluse)")

# --- 3. MISE EN PRATIQUE (Le Pipeline) ---
equipe = [
    # Instance de base
    Employe({"nom": "Alice", "salaire_base": 2500}),
    # Instance spécialisée : on envoie bien un dict ET un nombre (500)
    DataScientist({"nom": "Bob", "salaire_base": 2500}, 500)
]

# POLYMORPHISME : Une seule boucle pour des objets différents
for e in equipe:
    # Python choisit automatiquement la bonne méthode selon l'objet
    e.calculer_paye()