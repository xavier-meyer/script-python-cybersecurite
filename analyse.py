import argparse
from modules.Log_Reader import LogReader
from modules.log_analyzer import LogAnalyzer
from modules.notification import Notification

def main():
    #construction d'un objet
    parser = argparse.ArgumentParser(description="Script d'analyse de logs")
    #ajouter la méthode add_argument à cet objet 
    #ajouter argument obligatoire
    parser.add_argument(
        "repertoire", help="Chemin vers le repertoire qui contient les fichiers de logs", type=str
    )
    parser.add_argument(
        "--pattern", help="Pattern pour filtrer les fichiers de log(par défaut 'secure*')", type=str, default="secure*"
    )
    parser.add_argument("--seuil", help="Seuil d'alerte pour les adresses IP suspectes", type=int, default=100)
    parser.add_argument("--intervalle", help="Intervalle de temps pour l'analyse des accès (par défaut '1min')", type=str, default="1min")
    parser.add_argument("--notifier", help="Notifier les évènements critiques par e-mail", action="store_true")
    parser.add_argument("--graph", help="Afficher un graphe des évenements critiques", action="store_true")
    parser.add_argument("--persister", help="Persister les évènements critiques dans SQLite", action="store_true")
    #recuperer les parametres passées dans l'appel de mon script
    args = parser. parse_args()

    #creer une instance de LogReader avec le chemin du répertoire
    lecteur = LogReader(args.repertoire)

    #trouver tous les fichiers de logs correspondant au pattern dans le repertoire
    fichiers_logs = lecteur.trouver_fichiers_logs(pattern=args.pattern)

    # si des fichiers de logs sont trouvés, les lire un par un et extraire les informations
    if fichiers_logs:
        for fichier_log in fichiers_logs:
            print(f"\nLecture du fichier : {fichier_log}")

        #lire et extraire les informations du fichier de logs
        lecteur.lire_et_extraire_logs(fichier_log)
        print("\nAnalyse des logs avec les méthodes traditionnelles...")

        # Créer le Dataframe une fois que tous les fichiers ont été lus
        lecteur.creer_dataframes()

        # Créer une instance de LogAnalyzer pour analyser les logs
        analyseur = LogAnalyzer(lecteur.df_logs)

        # Analyser la fréquence des adresses IP
        lignes_suspectes = analyseur.analyser_frequence_ips(intervalle_temps=args.intervalle, seuil_alerte=args.seuil)

        if lignes_suspectes:
            if args.graphe:
                # Afficher un graphe des événements critiques
                analyseur.afficher_evenements_par_date()

            if args.notifier:
                # Envoyer une notification par email si des événements critiques sont détectés
                print("Événements critiques détectés, envoi d'une notification par email...") 
            
                # Créer une instance de Notification avec le fichier de configuration
                notification = Notification()

                # Envoyer la notification avec les événements critiques
                notification.envoyer_notification_evenements_critiques(lignes_suspectes[:10])
        else:
            print("Aucun événement critique détecté.")

        # Afficher le DataFrame contenant les informations extraites
        #lecteur.afficher_dataframe()
      
    else:
        print(f"Aucun fichier de logs correspondant au pattern '{args.pattern}' n'a été trouvé dans le répertoire.")


#s'assurer que la fonction main est executée que lorsque le fichier a été appellé comme script
if __name__ == "__main__":
    main()

