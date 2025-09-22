import os
import fnmatch
import re
import pandas as pd #importer Pandas pour utiliser les DataFrames

class LogReader:
    def __init__(self, repertoire):
        """
        Constructeur qui va initialiser l'objet avec le chemin du repertoire contenant les fichiers
        """
        self.repertoire = repertoire
        self.lignes_extraites = [] # Liste pour accumuler les lignes extraites
        self.df_logs = pd.DataFrame(columns=['DateHeure', 'Evenement', 'Utilisateur', 'AdresseIp']) # DataFrame pour stocker les informations extraites
    def trouver_fichiers_logs(self, pattern="secure*"):
        """
        Parcourt un dossier et renvoie une liste de fichiers de l'extension spécifiée

        Paramètres : 
        dossier(str) : Chemin vers le dossier à parcourir.
        extension (str) : Extension des fichiers à rechercher (par defaut '.log').

        retourne:
        list: Liste des fichiers de logs trouvés.
        """

        fichiers_logs = []
        try: 
            #parcourt le dossier et récupère tous les fichiers avec l'extension donnée
            #La méthode os.listdir() en Python est utilisée pour obtenir la liste des fichiers et des répertoires présents dans un répertoire donné
            #Elle renvoie une liste contenant les noms des fichiers et des répertoires présents dans le répertoire spécifié
            for fichier in os.listdir(self.repertoire):
                # comparer chaque fichier du repertoire avec le pattern envoyé en argument
                if fnmatch.fnmatch(fichier, pattern):
                    #nous utilisons une compréhension de liste pour obtenir le chemin complet de chaque élément en les concaténant avec le chemin d'origine à l'aide de os.path.join()
                    fichiers_logs.append(os.path.join(self.repertoire, fichier))
            return fichiers_logs
        except FileNotFoundError:
            print(f"Erreur: Le dossier {self.repertoire} n'a pas été trouvé. ")
            return []


    def lire_et_extraire_logs(self, fichier_log):
        # documentation automatique
        """
        Lit un fichier de logs ligne par ligne, extrait les informations clés avec une regex,
        et stocke ces informations dans une liste de dictionnaires.

        paramètres :
        fichier_log (str) : Chemin vers le fichier des logs à lire.
        """

        regex =  r"([A-Za-z]{3} \d{2} \d{2}:\d{2}:\d{2}) .* (Invalid user|Failed password) (\w+) from (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"

          
        try:
            with open(fichier_log, 'r') as f:
                for ligne in f:
                    match = re.search(regex, ligne)
                    if match:
                        date_heure = match.group(1)
                        evenement = match.group(2)
                        utilisateur = match.group(3)
                        adresse_ip = match.group(4)

                        # Accumuler les informations sous forme de dictionnaire dans une liste    
                        nouvelle_ligne = {
                            'DateHeure': date_heure,
                            'Evenement': evenement,
                            'Utilisateur': utilisateur,
                            'AdresseIp': adresse_ip        
                           
                        }
                        self.lignes_extraites.append(nouvelle_ligne)

            print(f"Le fichier {fichier_log} a été lu et les informations ont été extraites avec succès.")

        except FileNotFoundError:
            print(f"Erreur: Le fichier {fichier_log} n'a pas été trouvé")    

    def creer_dataframes(self):
        """
        Crée un DataFrame Pandas à partir des lignes extraites et l'affecte à l'attribut df_logs.       
        """
        if self.lignes_extraites:
            self.df_logs = pd.DataFrame(self.lignes_extraites)
            self.lignes_extraites.clear() #effacer la liste des lignes extraites
            print("Le DataFrame a été crée avec succès.")
        else:
            print("Aucune ligne n'a été extraite. Le DataFrame est vide.")   

    def afficher_dataframe(self):
        """
        Afficher le DataFrame contenant les informations extraites des logs.

        """

        print("\nDataFrame des logs extraits:")
        print(self.df_logs)
        
                

