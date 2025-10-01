
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import sqlite3

class LogAnalyzer:
    def __init__(self, df_logs):
        """
        Constructeur qui initialise l'objet LogAnalyzer avec un DataFrame contenant les logs extraits.

        Paramètres: 
        df_logs (pd.DataFrame) : Le DataFrame contenant les informations extraites des logs.

        """
        self.df_logs = df_logs

    def analyser_frequence_ips(self, intervalle_temps='1min', seuil_alerte = 10):    
        """
        Analyse la fréquence d'apparition des adresses IP dans les logs.
        Détecte les adresses IP suspectes qui se connectent trop souvent de manière trop rapprochées.

        Paramètres :
        intervalle_temps (str) : Intervalle de temps pour l'analyse (par ex: '1min' pour une minute).
        seuil_alerte (int) : Nombre d'accès au-delà duquel une adresse IP est considérée comme suspecte.
        """

        if not self.df_logs.empty:
            #  Convertir la colonne 'Date/Heure' en datetime si ce n'est pas déjà fait
            try:
                self.df_logs['DateHeure'] = pd.to_datetime(self.df_logs['DateHeure'], format='%b %d %H:%M:%S')
            except Exception as e:
                print(f"Erreur lors de la conversion des dates : {e}")    
                return
            
            # Grouper par adresse IP et intervalle de temps
            acces_par_ip = self.df_logs.set_index('DateHeure').groupby(
                [pd.Grouper(freq=intervalle_temps), 'AdresseIp']
            ).size()    
         
            # Filtrer les adresses IP qui dépassent le seuil d'alerte
            acces_suspects = acces_par_ip[acces_par_ip > seuil_alerte]

                # Afficher les résultats
            if not acces_suspects.empty:
                print(f"\nAccès suspects détectés (plus de {seuil_alerte} accès par IP dans {intervalle_temps}) :")
                print(acces_suspects)
            else:
                print(f"Aucun accès suspect détecté dans l'intervalle de{intervalle_temps}.")
        else:
            print("Le DataFrame est vide. Veuillez charger les logs avant l'analyse.")

    def afficher_evenements_par_date(self):
        """
        Affiche un graphique de l'évolution des événements critiques par date.
        :param logs_df: DataFrame Pandas contenant les logs avec une colonne 'Date/Heure'.
        """
        if not self.df_logs.empty:
            # Convertir la colonne 'Date/Heure' en datetime si ce n'est pas déjà fait
            try:
                self.df_logs['DateHeure'] = pd.to_datetime(self.df_logs['DateHeure'], format='%b %d %H:%M:%S')
            except Exception as e:
                print(f"Erreur lors de la conversion des dates : {e}")
                return

        # Compter le nombre d'événements critiques par jour
        evenements_par_date = self.df_logs.groupby(self.df_logs['DateHeure'].dt.date).size()

        # Créer le graphique linéaire
        plt.figure(figsize=(10, 6))
        plt.plot(evenements_par_date.index, evenements_par_date.values, marker='o', linestyle='-', color='blue')

        # Ajouter des titres et des labels
        plt.title("Évolution des événements critiques par date")
        plt.xlabel("Date")
        plt.ylabel("Nombre d'événements critiques")

        # Afficher le graphique
        plt.grid(True)
        plt.xticks(rotation=45)  # Rotation des dates pour une meilleure lisibilité
        plt.tight_layout()
        plt.show()

    def persister_evenements_critique(self):
        cn = sqlite3.connect('logs_analyses.db')

        # Créer un curseur pour exécuter des requêtes SQL
        cur = cn.cursor()

        # Créer une table pour stocker les événements critiques, si elle n'existe pas déjà
        cur.execute('''
            CREATE TABLE IF NOT EXISTS evenement_suspect (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date_heure DATETIME,
                evenement TEXT,
                utilisateur TEXT,
                adresse_ip TEXT
            )
        ''')

        # Sauvegarder les changements
        cn.commit()

        # Parcourir les logs et insérer chaque ligne dans la base de données
        for index, ligne in self.df_logs.iterrows():
            cur.execute('''
                INSERT INTO evenement_suspect (date_heure, evenement, utilisateur, adresse_ip)
                VALUES (?, ?, ?, ?)
            ''', (ligne['DateHeure'].strftime('%Y-%m-%d %H:%M:%S'), ligne['Evenement'], 
                    ligne['Utilisateur'], ligne['AdresseIP']))

        # Sauvegarder les changements
        cn.commit()
        cn.close()

    