#!/usr/bin/env python3

"""
JOUR 1 : Syntaxe et Structures de Données de base
------------------------------------------------
OBJECTIFS : 
- Maîtriser les types de variables (str, int, float, bool).
- Manipuler les Listes et comprendre l'indexation.
- Apprendre les Boucles 'for' pour automatiser des tâches répétitives.

CONCEPTS CLÉS :
- Stockage de données simples.
- Itération sur une collection.
- Logique conditionnelle (if/else).
"""

#? OBJET

""" Un objet est une valeur en mémoire, avec un type et éventuellement des données 
# (ex : un entier, une liste, une instance de classe, une fonction…).

Quand tu fais x = 3, x est juste un nom qui pointe vers l’objet entier 3. """""





#? CLASS
class Personne:
    pass

#Ici Personne est une classe, pas encore un objet concret.





#? INSTANCE

# Une instance est un objet créé à partir d’une classe.
p = Personne()  # p est une instance de Personne
# p et q = Personne() sont deux instances différentes, avec leur propre état. */

#? ATTRIBUT
""" Un attribut, c’est tout ce qui vient après un point (obj.truc).
Types d’attributs :
    Attribut de données (variable) : p.nom, p.age.
    Attribut méthode (fonction attachée) : p.parler, p.marcher.""" 

class Personne:
    espece = "humaine" # variable de classe (attribut de la classe)

    def __init__(self, nom):
        self.nom = nom # variable d’instance

p = Personne("Alice")
print(p.nom)
print(p.espece)

class Personne:
    # Attribut de classe : commun à toutes les personnes
    espece = "humaine"

    def __init__(self, nom, age):
        # Attributs d'instance : propres à chaque objet
        self.nom = nom
        self.age = age
        
    def se_presenter(self):
        # Utilise les attributs d'instance + l'espèce
        # self.espece lit d'abord sur l'instance, puis sur la classe
        print(f"je m'appelle {self.nom}, j'ai {self.age} ans, espèce: {self.espece}")

    def changer_nom(self, nouveau_nom):
        # Ne change que le nom de CETTE personne (l'instance self)
        self.nom = nouveau_nom

    def changer_espece_pour_tous(self, nouvelle_espece):
        # Change l'attribut de CLASSE : impacte toutes les personnes
        Personne.espece = nouvelle_espece


# Création de deux instances différentes de Personne
p1 = Personne("Alice", 30)
p2 = Personne("Bob", 25)

# Présentation initiale : même espèce, noms différents
p1.se_presenter()   # Alice, humaine
p2.se_presenter()   # Bob, humaine

# On change seulement le nom de p1
p1.changer_nom("Charlie")
p1.se_presenter()   # Charlie, humaine
p2.se_presenter()   # Bob, humaine (inchangé)

# On change l'espèce pour TOUT LE MONDE via la classe
p1.changer_espece_pour_tous("mutant")
p1.se_presenter()   # Charlie, mutant
p2.se_presenter()   # Bob, mutant

# Exécution du code :
p1.se_presenter()
p2.se_presenter()





#? FONCTION 

# def = C'est le mot-clé pour dire "Je définis une fonction".
# multiplication = C'est le nom (étiquette) de ta machine (choisis un nom clair !).
# chiffre = c'est le paramètre - variable (l'entrée) de ma machine
# return = c'est la sotie de la machine
def multiplication(chiffre) :
    resultat = chiffre * 15 
    return resultat

somme = multiplication(78)
print(somme)




#? La syntaxe "Magique" (self et __init__)

class DataBatch:
    """
    Classe simulant un lot de données (Batch).
    En ingénierie de données, un 'Batch' est un paquet de données 
    traité en une seule fois.
    """

    def __init__(self, nom_du_fichier: str):
        """
        CONSTRUCTEUR : Prépare l'objet avec ses données initiales.
        :param nom_du_fichier: Chaine de caractères (ex: 'ventes.csv')
        """
        # Attribut (Mémoire de l'objet)
        self.nom_du_fichier = nom_du_fichier

    def extraire(self) -> None:
        """Simule l'étape 'Extract' d'une pipeline ETL."""
        print(f"Fichier: {self.nom_du_fichier}")
    
    def nettoyer(self) -> None:
        """
        Simule l'étape 'Transform' (Nettoyage/Standardisation).
        Vérifie la validité de la donnée avant transformation.
        """
        # VÉRIFICATION : On s'assure que la donnée n'est pas vide (Protection)
        if self.nom_du_fichier == "":
            print("Erreur: Nom de fichier invalide (chaîne vide)")
        
        # TRANSFORMATION : Si tout est bon, on applique la modification
        else:
            # .upper() est une méthode native de Python pour les chaînes (strings)
            self.nom_du_fichier = self.nom_du_fichier.upper()
            print(f"Nom nettoyé: {self.nom_du_fichier}")

# --- ZONE D'EXÉCUTION (TESTS) ---

# Test 1 : Cas nominal (tout se passe bien)
batch_valide = DataBatch("donnees_meteo.csv")
batch_valide.nettoyer()

# Test 2 : Cas d'erreur (pour vérifier notre sécurité IF/ELSE)
batch_vide = DataBatch("")
batch_vide.nettoyer()





#? Les Listes (Iterables)

class DataBatch:
    def __init__(self, nom_du_fichier: str):
        self.nom_du_fichier = nom_du_fichier

    def nettoyer(self) -> None:
        # On met en majuscule
        self.nom_du_fichier = self.nom_du_fichier.upper()
        print(f"✅ Fichier traité : {self.nom_du_fichier}")

# --- TON TRAVAIL D'AUTOMATISATION ---

# 1. Crée une liste avec 3 noms de fichiers (ex: "data1.csv", etc.)
mes_fichiers = ["janvier.csv", "fevrier.csv", "mars.csv"] # <--- À remplir !

# 2. Lance la boucle pour parcourir la liste
for nom in mes_fichiers:
    # 3. Crée l'objet en utilisant la variable 'nom'
    batch = DataBatch(nom)
    
    # 4. Appelle la méthode nettoyer
    batch.nettoyer()





#* EXERCICES 1

    class FrigoConnecte:
        def __init__(self, nom_de_frigo: str, temperature: int) :
            self.nom_de_frigo = nom_de_frigo
            self.temperature = temperature

        def verifier_alerte(self) -> None :
            if self.temperature >= 5:
                print(f"ALERTER {self.nom_de_frigo} : Trop chaud ({self.temperature}) ! 🚨")
            else:
                print(f"{self.nom_de_frigo}: Température OK ✅")

    releves = [2, 8, 4]

    for f in releves:
        batch = FrigoConnecte("Frigo_A", f)

        batch.verifier_alerte()





 #* EXERCICES 2

class Bagage:
    def __init__(self, id_bagage: str, poids: float):
        self.id_bagage = id_bagage
        self.poids = poids
        
    def calculer_frais(self):
        if self.poids > 20:
            print(f"{self.id_bagage} : SURPOIDS ! Frais de 30€")
        else:
            print(f"Bagage {self.id_bagage} : Poids conforme")
    
poids_recus = [15.5, 23.0, 12.0, 20.1]

for p in poids_recus:
    batch = Bagage("B-101", p)

    batch.calculer_frais()





 #* --- EXERCICE 3 : VALIDATION DE DONNÉES AVEC GÉNÉRATION D'UN ID UNIQUE BASÉ SUR L'INDEXE---

class PieceMecanique:
    def __init__(self, nom: str, diametre: float):
        # Initialisation des attributs (l'état de l'objet)
        self.nom = nom
        self.diametre = diametre

    def verifier(self):
        """Vérifie si la donnée est dans la plage de tolérance (Data Quality)."""
        # Utilisation de l'opérateur logique 'and' pour borner la valeur
        if self.diametre > 9.8 and self.diametre <= 10.2:
            print(f"Pièce {self.nom} : CONFORME")
        else :
            print(f"Pièce {self.nom} : REJETÉE")

diametre_piece = [10.0, 9.5, 10.1, 12]

# On utilise enumerate pour générer un ID unique basé sur l'index (i)
for i, d in enumerate(diametre_piece):
    # Création dynamique de l'identifiant (ex: Pièce_1, Pièce_2...)
    id_genere = f"Pièce_{i + 1}"

    # Instanciation de l'objet avec l'ID et la valeur de la liste
    p = PieceMecanique(id_genere, d)
    p.verifier()





#* --- EXERCICE 4 : SURVEILLANCE DE FLUX (DETECTION D'ANOMALIES) ---

class Transaction:
    def __init__(self, id_transaction: str, montant: float):
        self.id_transaction = id_transaction
        self.montant = montant

    def analyser(self):
        """Simule un moteur de détection de fraude."""
        if self.montant > 1000.0:
            print(f"ALERTE FRAUDE : transaction {self.id_transaction} de {self.montant}")
        else:
            print(f"Transaction {self.id_transaction} validée")

montants = [120.50, 4500.0, 89.90, 1200.0]

# Automatisation de la création de transactions avec ID incrémenté
for i, m in enumerate(montants) :
    # Formatage de l'ID avec des zéros (T-001, T-002...)
    id_genere = f"T-00{i + 1}"
    
    t = Transaction(id_genere, m)
    t.analyser()





#* --- EXERCICE 5 : FUSION DE SOURCES (DATA JOINING) ---

class Fusee:
    def __init__(self, nom: str, carburant: int):
        self.nom = nom
        self.carburant = carburant

    def lancer_decollage(self):
        """Méthode de prise de décision finale (Business Logic)."""
        if self.carburant < 50:
            print(f"Décollage annulé pour {self.nom}")
        else:
            print(f"3... 2... 1... Décollage de {self.nom} 🚀")

noms = ["Apollo", "Artemis", "Falcon"]
niveaux_carburant = [30, 80, 45]

# La fonction zip() permet de parcourir deux listes en parallèle (comme une jointure)
for n, c in zip(noms, niveaux_carburant):
    # n reçoit l'élément de 'noms', c reçoit l'élément de 'niveaux_carburant'
    vaisseau = Fusee(n, c)
    vaisseau.lancer_decollage()
