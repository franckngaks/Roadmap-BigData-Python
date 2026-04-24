#!/usr/bin/env python3

"""
SYNTHÈSE JOURNÉE 5 : INDUSTRIALISATION & FLUX DE FICHIERS
---------------------------------------------------------
1. GESTION DES FICHIERS (Context Manager) :
   - Utilisation de 'with open() as f' : Garantit la fermeture propre du fichier.
   - Modes d'ouverture : 'r' (read), 'w' (write), 'a' (append).

2. LECTURE DE DONNÉES MASSIVES :
   - Parcours ligne par ligne avec des boucles (for line in f).
   - Nettoyage automatique des caractères invisibles (\n) avec .strip().

3. AUTOMATISATION (Pipeline) :
   - Combiner le @classmethod (le transformateur) avec la lecture de fichier.
   - Stockage des objets créés dans une liste globale pour traitement ultérieur.

4. EXPORTATION :
   - Écriture des résultats (ex: calculs de taxes) dans un nouveau fichier de sortie.
"""

#* --- EXEMPLE ---

class Vehicule:
    def __init__(self, infos: dict):
        self.marque = infos.get("marque", "Inconnue")
        self.modele = infos.get("modele", "Inconnu")
        self.annee = infos.get("annee", 0)

    @classmethod
    def depuis_log(cls, data_brut):
        """
        TRANSFORMATEUR INTELLIGENT (Factory Polymorphe)
        Cette méthode décide quelle classe instancier selon les données reçues.
        """
        parts = data_brut.split("/")
        
        # Préparation du dictionnaire de base (commun à tous)
        infos = {
            "marque": parts[0],
            "modele": parts[1],
            "annee": int(parts[2])
        }
        
        # LOGIQUE INTELLIGENTE :
        # Si on a 4 éléments, c'est un Camion (la 4ème est la charge)
        if len(parts) == 4:
            charge = int(parts[3])
            return Camion(infos, charge)
        
        # Sinon, c'est un véhicule standard
        else:
            return Vehicule(infos)

    def calculer_taxe(self):
        return 150

    def afficher(self):
        print(f"[VÉHICULE] {self.marque} {self.modele} ({self.annee}) | Taxe: {self.calculer_taxe()}€")
    
class Camion(Vehicule):
    def __init__(self, infos, charge_max):
        super().__init__(infos)
        self.charge_max = charge_max

    def calculer_taxe(self):
        # Surcharge : Base (150) + 300 = 450
        return super().calculer_taxe() + 300

    def afficher(self):
        print(f"[CAMION]   {self.marque} {self.modele} ({self.charge_max}T) | Taxe: {self.calculer_taxe()}€")

# --- LE PIPELINE DE DONNÉES ---

parking = []

print("--- ANALYSE DU FICHIER DE DONNÉES ---")

try:
    # On utilise 'with' pour garantir la fermeture du fichier
    with open("parking.txt", "r", encoding="utf-8") as f:
        for ligne in f:
            # Nettoyage : on enlève le \n à la fin de chaque ligne
            propre = ligne.strip()
            
            if propre:
                # L'usine (Vehicule) décide seule de créer un Vehicule ou un Camion
                objet = Vehicule.depuis_log(propre)
                parking.append(objet)
                print(f"Importé : {objet.marque} {objet.modele}")

except FileNotFoundError:
    print("Erreur : Le fichier 'parking.txt' n'existe pas.")

# --- RÉSULTAT FINAL ---
print("\n--- INVENTAIRE DU PARKING (ÉTAT FINAL) ---")
total_taxes = 0

for v in parking:
    v.afficher() # Le polymorphisme choisit le bon 'afficher' tout seul
    total_taxes += v.calculer_taxe()

print(f"\nRecette totale prévue : {total_taxes}€")

print("--- FIN ---")






#* --- EXERCICE 1 ---

class Colis:
    def __init__(self, infos: dict):
        self.id = infos.get("id", 0)
        self.nom = infos.get("nom", "Aucun nom")
        self.poids = infos.get("poids", 0)
    
    def calculer_frais(self):
        return self.poids * 5
    
    @classmethod
    def depuis_ligne(cls, ligne_brute):

        parts = ligne_brute.split("/")

        infos = {
            "id": parts[0],
            "nom": parts[1],
            "poids": float(parts[2])
        }

        if parts[3] == "Express":
            return ColisExpress(infos)
        else:
            return Colis(infos)
        
    def afficher(self):
        frais = self.calculer_frais()
        print(f"{self.id} {self.nom} {self.poids} | Frais: {frais}")

class ColisExpress(Colis):
    def calculer_frais(self):
        return  super().calculer_frais() + 20

    def afficher(self):

        frais = self.calculer_frais()
        print(f"{self.id} {self.nom} {self.poids} | Frais: {frais}")

livraisons = []

print("--- IMPORTATION DES COLIS ---")
try:
    with open("colis.txt", "r", encoding="utf-8") as f:
        for ligne in f:
            infos = ligne.strip()
            if infos:
                # Utilisation de l'usine
                objet = Colis.depuis_ligne(infos)
                livraisons.append(objet)
                print(f"Importé : Colis de {objet.nom}")
except FileNotFoundError:
    print("Erreur : Le fichier 'colis.txt' n'a pas été trouvé.")

print("--- FIN ---")





#* --- EXERCICES 2 ---

# --- DÉFINITION DES CLASSES (Le "Moule") ---

class Visiteur:
    """
    Classe de base représentant un visiteur générique.
    Sert de fondation pour l'héritage.
    """
    def __init__(self, infos: dict):
        # Initialisation sécurisée des attributs avec des valeurs par défaut
        self.id = infos.get("id")
        self.nom = infos.get("nom")
        self.age = infos.get("age")

    def calculer_prix(self):
        """Définit le tarif de base applicable à tous."""
        return 30
    
    @classmethod
    def depuis_ligne(cls, data_brut):
        """
        FACTORY METHOD (Usine)
        Transforme une ligne de texte brut en un objet Python structuré.
        """
        # 1. Découpage de la chaîne de caractères selon le délimiteur "/"
        parts = data_brut.split("/")

        # 2. Préparation d'un dictionnaire intermédiaire 'infos'
        # On convertit l'âge en entier (Casting) car le texte brut est toujours une chaîne.
        infos = {
            "id": parts[0],
            "nom": parts[1],
            "age": int(parts[2]),
            "type_pass": parts[3]
        }

        # 3. ROUTAGE INTELLIGENT
        # On décide quel type d'objet créer en fonction de la donnée 'age'.
        if int(parts[2]) < 13:
            return Enfant(infos)
        else:
            return Adulte(infos)
    
    def afficher(self):
        """Affiche les informations de base du visiteur."""
        frais = self.calculer_prix()
        print(f"{self.nom} {self.age} ans | Frais: {frais}€")
        
class Enfant(Visiteur):
    """Classe spécialisée pour les enfants (Héritage de Visiteur)."""
    def calculer_prix(self):
        # SURCHARGE : On récupère le prix du parent et on applique la réduction de 50%.
        return super().calculer_prix() / 2
    
class Adulte(Visiteur):
    """Classe spécialisée pour les adultes avec gestion du pass."""
    def __init__(self, infos):
        # On appelle le constructeur du parent pour les données communes.
        super().__init__(infos)
        # On ajoute l'attribut spécifique au pass.
        self.type_pass = infos.get("type_pass")

    def calculer_prix(self):
        # On récupère le tarif de base (30€).
        prix = super().calculer_prix()

        # Logique métier : supplément de 15€ si le pass est Premium.
        if self.type_pass == "Premium":
            return prix + 15
        else:
            return prix
        
    def afficher(self):
        # Surcharge de l'affichage pour inclure le type de pass.
        frais = self.calculer_prix()
        print(f"{self.nom}, {self.age} ans | Pass: {self.type_pass} | Frais: {frais}€")

# --- LE PIPELINE (Script d'exécution) ---

parc = [] # Liste de stockage pour nos objets (La "Base de données" en mémoire)

print("--- IMPORTATION DES DONNÉES ---")
try:
    # Ouverture sécurisée du fichier source.
    with open("visiteurs.txt", "r", encoding="utf-8") as f:
        for lignes in f:
            # Nettoyage des espaces et retours à la ligne (\n).
            infos_brutes = lignes.strip()
            
            # Vérification : on ne traite que les lignes qui ne sont pas vides.
            if infos_brutes:
                # Appel à l'usine pour transformer le texte en objet (Enfant ou Adulte).
                objet = Visiteur.depuis_ligne(infos_brutes)
            
                # Ajout de l'objet à notre collection.
                parc.append(objet)
                print(f"Visiteur {objet.nom} chargé avec succès.")

except FileNotFoundError:
    # Gestion de l'erreur si le fichier source est manquant.
    print(f"Erreur : Le fichier 'visiteurs.txt' n'a pas été trouvé.")

# --- TRAITEMENT ET ANALYSE FINALE ---
print("\n--- ÉTAT DES VENTES ---")
# On boucle sur la liste d'objets pour déclencher le comportement spécifique de chacun.
for p in parc:
    p.afficher() # Le polymorphisme choisit automatiquement le bon 'afficher'.

print(f"-----------FIN--------------")

class Reservation:
    def __init__(self, infos):
        self.id = infos.get("id", "ID manquat")
        self.nom = infos.get("nom", "Aucun nom trouvé")
        self.nuits = infos.get("nuits", 0)
        self.type = infos.get("type", "Acune particulartié")
    
    def calculer_total(self):
        calcul = self.nuits * 100

        return calcul
    
    @staticmethod
    def est_long_sejour(nuits):
        if nuits > 7:
            return True
        else:
            return False
    
    @classmethod
    def depuis_ligne(cls, data):
        parts = data.split("/")

        infos = {
            "id": parts[0],
            "nom": parts[1],
            "nuits": int(parts[2]),
            "type": parts[3]
        }

        if parts[3] == "Suite":
            return ChambreSuite(infos)
        else:
            return ChambreSimple(infos)
        
class ChambreSimple(Reservation):
    def __init__(self, infos):
        super().__init__(infos)

    def afficher(self):
        prix = super().calculer_total()

        print(f"{self.nom} | nombre de nuits {self.nuits} | prix total: {prix}")

class ChambreSuite(Reservation):

    def calculer_total(self):
        surcharge = self.nuits * 150

        return surcharge
    
    def afficher(self):
        prix = self.calculer_total()
        etoile = " ⭐️" if self.est_long_sejour(self.nuits) else ""

        print(f"{etoile} [PREMIUM] {self.nom} | nombre de nuits {self.nuits} | prix total: {prix}")


planning = []
ca_total = 0


try:
    with open("reservations.txt", "r", encoding="utf-8") as f:
        for lignes in f:
            infos = lignes.strip()

            if infos:
                objet = Reservation.depuis_ligne(infos)

                planning.append(objet)
                print(f"réservation de {objet.nom} chargé avec succès")

except FileNotFoundError:
    print(f"fichier reservations.txt non trouvé")

for r in planning:
    r.afficher()

    ca_total += r.calculer_total()

print(f"chiffre d'affaire total {ca_total}")

print(f"-----------FIN--------------")

class Produit:
    def __init__(self, infos: dict):
        self.id = infos.get("id", "S00")
        self.nom = infos.get("nom", "Inconnu")
        self.quantite = infos.get("quantite", 0)
        self.prix = infos.get("prix", 0.0)

    def calculer_valeur(self):
        return self.quantite * self.prix

    @staticmethod
    def est_critique(quantite):
        if quantite < 20:
            return True
        else:
            return False
        
    @classmethod
    def depuis_ligne(cls, data_brut):
        parts = data_brut.split("/")

        infos = {
            "id": parts[0],
            "nom": parts[1],
            "quantite": int(parts[2]),
            "prix": float(parts[3])
        }

        if parts[4] == "Frais":
            return ProduitFrais(infos)
        else:
            return ProduitHighTech(infos)
    
class ProduitFrais(Produit):
    def calculer_valeur(self):
        return super().calculer_valeur() * 1.10

    
    def afficher(self):
        valeur = self.calculer_valeur()

        print(f"[FROID]: {self.nom} | {self.quantite} | {valeur}")
    
class ProduitHighTech(Produit):
    def calculer_valeur(self):
        return super().calculer_valeur() + 50
    
    def afficher(self):
        valeur = self.calculer_valeur()
        reappro = "⚠️ RÉAPPRO" if self.est_critique(self.quantite) else ""
        print(f"[ELECTRONIQUE]: {self.nom} | {self.quantite} | {valeur} | {reappro}")

stock_global = []
valeur_entrepot = 0

try:
    with open("stocks.txt", "r", encoding="utf-8") as f:
        for lignes in f:
            infos = lignes.strip()

            if infos:
                objet = Produit.depuis_ligne(infos)
               
                stock_global.append(objet)
                print(f"stock {objet.nom} chargé avec succès")

except FileNotFoundError:
    print(f"fichier stocks.txt non trouvé")

for s in stock_global:
    s.afficher()

    valeur_entrepot += s.calculer_valeur()
print(f"chiffre d'affaire total {valeur_entrepot}")




print(f"-----------FIN--------------")

# --- DÉFINITION DES CLASSES (Le Modèle de Données) ---

class Billet:
    """Classe parente représentant la structure de base d'un billet."""
    
    def __init__(self, infos):
        """Constructeur : Initialise les attributs communs à tous les billets."""
        self.id = infos.get("id", "Non trouvé")
        self.film = infos.get("film", "Film inconnu")
        self.prix_base = infos.get("prix_base", 0)
        # L'attribut type est stocké pour mémoire, bien que le routage soit fait en amont
        self.type = infos.get("type", "Aucune particularité")
    
    def calculer_prix(self):
        """Retourne le tarif de base (méthode destinée à être surchargée)."""
        return self.prix_base
    
    @staticmethod
    def est_cher(prix_base):
        """
        MÉTHODE STATIQUE : Expert indépendant.
        Vérifie une règle métier simple sans avoir besoin de l'instance.
        """
        return prix_base > 13
    
    @classmethod
    def depuis_ligne(cls, data_brut):
        """
        FACTORY METHOD (Usine) : Transformateur de données.
        Transforme une ligne de texte brut en un objet Python structuré.
        """
        # 1. Découpage de la chaîne selon le délimiteur '/'
        parts = data_brut.split("/")

        # 2. Préparation du dictionnaire de données avec conversion (Casting)
        infos = {
            "id": parts[0],
            "film": parts[1],
            "prix_base": float(parts[2]) # Conversion str -> float pour le calcul
        }

        # 3. ROUTAGE : Choix de la classe à instancier selon le 4ème élément
        if parts[3] == "3D":
            return Billet3D(infos)
        else:
            return BilletStandard(infos)
    
class BilletStandard(Billet):
    """Spécialisation pour les séances classiques."""
    
    def __init__(self, infos):
        # Appelle le constructeur de la classe mère (Billet)
        super().__init__(infos)

    def afficher(self):
        """Affichage simple pour les billets standards."""
        # Utilisation de calculer_prix() pour rester cohérent avec la structure
        print(f"{self.film}: {self.prix_base}€")

class Billet3D(Billet):
    """Spécialisation pour les séances 3D avec suppléments."""
    
    def __init__(self, infos):
        # Appelle le constructeur de la classe mère
        super().__init__(infos)

    def calculer_prix(self):
        """SURCHARGE : Ajoute les frais de lunettes 3D au tarif de base."""
        return self.prix_base + 3
    
    def afficher(self):
        """Affichage enrichi avec badges et prix calculé."""
        # On récupère le prix final (avec le supplément)
        prix_final = self.calculer_prix()
        
        # Logique de badge : on interroge l'expert statique du père
        luxe = " 💎 LUXE" if self.est_cher(prix_final) else ""

        print(f"[SÉANCE 3D]{luxe} {self.film} | prix: {prix_final}€")


# --- LE PIPELINE (Extraction, Transformation, Analyse) ---

ventes_soiree = [] # Liste de stockage (Le "Parking" des objets)
recette_totale = 0 # Accumulateur pour la statistique globale

print("--- PHASE 1 : IMPORTATION ET NETTOYAGE ---")
try:
    # Ouverture sécurisée du fichier source
    with open("billetterie.txt", "r", encoding="utf-8") as f:
        for lignes in f:
            # Nettoyage des caractères invisibles (\n)
            donnees_nettes = lignes.strip()

            if donnees_nettes:
                # Transformation de la ligne en objet via l'usine (Factory)
                objet = Billet.depuis_ligne(donnees_nettes)

                # Ajout de l'objet à la collection
                ventes_soiree.append(objet)
                print(f"Chargé : {objet.film}")

except FileNotFoundError:
    # Gestion d'erreur si le fichier est manquant
    print(f"Erreur : Le fichier 'billetterie.txt' n'a pas été trouvé.")

# --- TRAITEMENT FINAL ---
print("\n--- PHASE 2 : RÉCAPITULATIF ET RECETTES ---")

# On parcourt notre liste d'objets (Polymorphisme en action)
for v in ventes_soiree:
     # Chaque objet exécute sa propre version de 'afficher'
     v.afficher()
     
     # On additionne le prix calculé de chaque billet au total de la soirée
     recette_totale += v.calculer_prix()

print("-" * 30)
print(f"Recette totale de la soirée : {recette_totale}€")