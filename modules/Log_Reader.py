import os
import fnmatch

class LogReader:
    def __init__(self, repertoire):
        """
        Constructeur qui va initialiser l'objet avec le chemin du repertoire contenant les fichiers
        """
        self.repertoire = repertoire
        self.lignes_lues = [] #attribut d'instance pour stocker des lignes
 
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


    def lire_logs(self, fichier_log):
        # documentation automatique
        """
        Lit un fichier de logs et renvoie son contenu sous forme de liste de lignes.

        paramètres :
        fichier_log (str) : Chemin vers le fichier des logs à lire.
        """
        try:
            with open(fichier_log, 'r') as f:
                self.lignes_lues = f.readlines()
            print(f"Le fichier {fichier_log} a été lu avec succès. ")
        except FileNotFoundError:
            print(f"Erreur : Le fichier {fichier_log} n'a pas été trouvé. ")
            self.lignes_lues = [] #réinitialiser en cas d'erreur

    def afficher_lignes_lues(self):
        """
        Affiche le nombre de lignes lues et les premières lignes du fichier.
        """        
        if self.lignes_lues:
            print(f"Nombre de lignes lues: {len(self.lignes_lues)}")
            print(f"Premières lignes du fichier :")
            #afficher les 5 premières lignes pour donner un apercu
            for ligne in self.lignes_lues[:5]:
                print(ligne.strip())
        else:
            print("Aucune ligne n'a été lue")        

