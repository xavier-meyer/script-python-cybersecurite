
import re 

# Exemple de ligne de log

log_line = "Aug 12 20:18:24 192.168.195.150 sshd[2487]: Invalid user roott from 89.208.103.230 port 57294"

# Exprerission rationnelle(regex)

regex = r"([A-Za-z]{3} \d{2} \d{2}:\d{2}:\d{2}) (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}) .* (Invalid user|Failed password) (\w+) from (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"

# Extraction des informations
match = re.search(regex, log_line)
if match:
    date_heure = match.group(1)
    localhost = match.group(2)
    evenement = match.group(3)
    utilisateur = match.group(4)
    adresse_ip = match.group(5)

    print(f"Date et heure : {date_heure}")
    print(f"LocalHost : {localhost}")
    print(f"Événement : {evenement}")
    print(f"Utilisateur : {utilisateur}")
    print(f"Adresse IP : {adresse_ip}")
    

    
    