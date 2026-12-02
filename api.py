import requests

def convertir_devise(montant, source="EUR", cible="USD"):
    url = f"https://frankfurter.dev"
    params = {"amount": montant, "from": source.upper(), "to": cible.upper()}
    
    try:
        reponse = requests.get(url, params=params, timeout=10)
    except requests.exceptions.RequestException:
        print("Erreur : Pas de connexion au réseau.")
        return None

    if reponse.status_code != 200:
        print(f"Erreur API ({reponse.status_code}) : Devise invalide ou introuvable.")
        return None

    data = reponse.json()
    resultat = data["rates"][cible.upper()]
    
    return {
        "montant": montant,
        "source": source.upper(),
        "cible": cible.upper(),
        "resultat": resultat,
        "date": data["date"]
    }
