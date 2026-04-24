#!/usr/bin/env python3

"""
SYNTHÈSE JOURNÉE 4 : ARCHITECTURE POO POUR LE DATA ENGINEERING
---------------------------------------------------------------
1. ENCAPSULATION & INITIALISATION (__init__) :
   - Centralisation des données dans un dictionnaire 'infos'.
   - Utilisation de .get() pour sécuriser la lecture des données.

2. MÉTHODES DE CLASSE (@classmethod) :
   - Rôle : "Usine" (Factory).
   - Usage : Transformer des données brutes (logs, texte, CSV) en objets propres.
   - Reçoit 'cls' (la classe) pour créer l'instance de manière flexible.

3. MÉTHODES STATIQUES (@staticmethod) :
   - Rôle : "Outil utilitaire" indépendant.
   - Usage : Validation ou calcul simple sans besoin d'accéder aux données de l'objet.

4. HÉRITAGE & EXTENSION :
   - Création de classes filles (Camion, Manga, Express) héritant de la base.
   - super().__init__() : Appelle le "papa" pour poser les fondations communes.

5. POLYMORPHISME & SURCHARGE (Overriding) :
   - Redéfinition d'une méthode parente (ex: calculer_taxe) dans la classe fille.
   - Permet d'avoir le même nom de commande pour des comportements différents.
"""

#* --- EXERCICE 1 ---
# --- 1. CLASSE PARENTE (La Base) ---
class Employe:
    def __init__(self, infos : dict):
        # Sécurisation : on extrait les données du dictionnaire
        self.nom = infos.get("nom", "Aucun nom trouvé")
        self.salaire_base = infos.get("salaire_base", 0)

    @staticmethod
    def est_salaire_valide(salaire_base):
        if salaire_base > 0:
            return True
        else:
            return False

    @classmethod
    def depuis_chaine(cls, data_brute):
        extraction = data_brute.split(",")

        nom_extrait = extraction[0]
        salaire_extrait = int(extraction[1])

        datas_propres = {
            "nom": nom_extrait,
            "salaire_base": salaire_extrait
        }

        return cls(datas_propres)
    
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

# Test de l'usine (classmethod)
charlie = Employe.depuis_chaine("Charlie,4000")
charlie.calculer_paye()

# Test du videur (staticmethod)
print(f"Salaire 4000 valide ? {Employe.est_salaire_valide(4000)}")
print(f"Salaire -500 valide ? {Employe.est_salaire_valide(-500)}")





#* --- EXERCICE 2 ---

class Joueur:
    def __init__(self, infos: dict):
        self.nom = infos.get("nom")
        self.potentiel = infos.get("potentiel")

    @staticmethod
    def est_eligible(potentiel):
        if potentiel > 70:
            return True
        else:
            return False
    
    @classmethod
    def depuis_vignette(cls, data_brut):
        extraction = data_brut.split("/")

        nom_extrait = extraction[0]
        potentiel_extrait = int(extraction[1])

        data_propre = {
            "nom": nom_extrait,
            "potentiel": potentiel_extrait
        }

        return cls(data_propre)

    def afficher_fiche(self):
        print(f"Joueur : {self.nom} | Potentiel : {self.potentiel}")

nouveau = Joueur.depuis_vignette("Demebele/85")
nouveau.afficher_fiche()

print(f"Est-ce que 65 est un potentiel suffisant ? {Joueur.est_eligible(80)}")





#* --- EXERCICE 3 ---

class Capteur:
    def __init__(self, infos: dict):
        self.id_capteur = infos.get("id_capteur")
        self.temperature = infos.get("temperature")

    @staticmethod
    def est_critique(temperature):
        if temperature > 40 or temperature < -10:
            return True
        else:
            return False
        
    @classmethod
    def depuis_log(cls, date_brut):
        extraction = date_brut.split("*")

        id_capteur_extrait = extraction[0]
        temperature_extrait = float(extraction[1])

        data_propre = {
            "id_capteur": id_capteur_extrait,
            "temperature": temperature_extrait
        }

        return cls(data_propre)

    def statut(self):
        print(f"Capteur {self.id_capteur} : Température actuelle de {self.temperature}°C")

c1 = Capteur.depuis_log("B7-South*22.5")
c1.statut()

c2 = Capteur.depuis_log("ALARM-X*45.2")
c2.statut()

print(f"Est-ce que 50°C est critique ? {Capteur.est_critique(50)} ?")





#* --- EXERCICE 4 ---

class ColisStantard:
    def __init__(self, infos: dict):
        self.id = infos.get("id", "Numéro de colis absent")
        self.destination = infos.get("destination", "Destination introuvable")
        self.poids = infos.get("poids", 0)

    @staticmethod
    def calculer_poids(poids_test):
        if poids_test > 30:
            return True
        else:
            return False
        
    def calculer_prix(self):

        return self.poids * 2
    
    @classmethod
    def trasformateur(cls, data_brut):
        extraction = data_brut.split("#")

        id_extrait = extraction[0]
        destination_extrait = extraction[1]
        poids_extraction = float(extraction[2])
    
        data_propre = {
            "id": id_extrait,
            "destination": destination_extrait,
            "poids": poids_extraction
        }

        return cls(data_propre)

    def afficher(self):
        prix = self.calculer_prix()
        print(f"Colis : {self.id}, direction : {self.destination}, poids : {self.poids}, Prix total : {prix}")


class Express(ColisStantard):
    def __init__(self, infos, taxe= 10.0):
        super().__init__(infos)

        self.taxe = taxe

    def calculer_prix(self):
    
        return super().calculer_prix() + 10

colis1 = ColisStantard.trasformateur("ABC-123#Lyon#12.5")
colis1.afficher()

colis2 = Express.trasformateur("EXP-999#Marseille#2.0")
colis2.afficher()

print(f"Poids du colis trop élevé {ColisStantard.calculer_poids(40)}")





#* --- EXERCICE 5 ---

class Bibliotheque:
    def __init__(self, infos : dict):
        self.titre = infos.get("titre")
        self.auteur = infos.get("auteur")
        self.nombre_de_pages = infos.get("nombre_de_pages")
    
    @staticmethod
    def calcul_pages(nombre_de_pages):
        if nombre_de_pages > 500:
            return True
        else:
            return False
        
    def calculer_temps_lecture(self):
        return self.nombre_de_pages * 1

        
    @classmethod
    def transformateur(cls, data_brut):
        
        extraction = data_brut.split(";")

        titre_extrait = extraction[0]
        auteur_extrait = extraction[1]
        nombre_de_pages = int(extraction[2])

        data_propre = {
            "titre": titre_extrait,
            "auteur": auteur_extrait,
            "nombre_de_pages": nombre_de_pages
        }

        return cls(data_propre)

    def affiche(self):
        pave = "un pavé" if self.calcul_pages(self.nombre_de_pages) else "un livre léger"
        print(f"Livre : {self.titre} | Auteur : {self.auteur} | Pages : {self.nombre_de_pages} ({pave})")        

class Manga(Bibliotheque):
    def __init__(self, infos, style):
        super().__init__(infos)

        self.style = style

    def calculer_temps_lecture(self):
        temps_standard = super().calculer_temps_lecture()
        return temps_standard * 0.5
    
    def affiche(self):
        super().affiche()
        print(f"-> Style : {self.style} | Temps de lecture estimé : {self.calculer_temps_lecture()} min")

livre1 = Bibliotheque.transformateur("1984;George Orwell;328")
livre1.affiche()

infos_one_piece = {
    "titre": "One Piece",
    "auteur": "Eiichiro Oda",
    "nombre_de_pages": 200
}

manga1 = Manga(infos_one_piece, "Shonen")
manga1.affiche()





#* --- EXERCICE 6 ---

class Vehicule:
    def __init__(self, infos: dict):
        self.marque = infos.get("marque", "Marque manquante")
        self.modele = infos.get("modele", "Modèle manquant")
        self.annee = infos.get("annee", 0)

    @staticmethod
    def verifier_collection(annee):
        if annee < 1990:
            return True
        else:
            return False
    
    @classmethod
    def depuis_log(cls, data_brut):
        extraction = data_brut.split("/")

        extraire_marque = extraction[0]
        extraire_modele = extraction[1]
        extraire_annee = int(extraction[2])

        data_propre = {
            "marque": extraire_marque,
            "modele": extraire_modele,
            "annee": extraire_annee
        }

        return cls(data_propre)
    
    def calculer_taxe(self):
        return 150

    def afficher(self):
        #Méthode pour visualiser les résultats
        statut = "Collection" if self.verifier_collection(self.annee) else "Standard"
        print(f"[{statut}] {self.marque} {self.modele} ({self.annee})")
        print(f" > Taxe à payer : {self.calculer_taxe()}€")
    
class Camion(Vehicule):
    def __init__(self, infos, charge_max):
        super().__init__(infos)

        self.charge_max = charge_max

    def calculer_taxe(self):
        total = super().calculer_taxe()
    
        return total + 300

    def afficher(self):
        #On ajoute la charge spécifique aux camions
        super().afficher()
        print(f" > Charge utile : {self.charge_max} tonnes")
    
voiture = Vehicule.depuis_log("Peugeot/208/2021")
voiture.afficher()

camion = {
    "marque": "Volvo",
    "modele": "FH",
    "annee": 2015,
}

camion_poids_lourd = Camion(camion, 20)
camion_poids_lourd.afficher()
