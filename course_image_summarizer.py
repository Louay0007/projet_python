import os
import sys
import base64
import json
import mimetypes
import requests

OPENROUTER_API_KEY = ""


def lire_cle_api():
    """Récupère la clé API OpenRouter à utiliser."""
    if OPENROUTER_API_KEY.strip():
        return OPENROUTER_API_KEY.strip()

    cle_env = os.getenv("OPENROUTER_API_KEY")
    if cle_env:
        return cle_env

    print("Erreur : aucune clé API OpenRouter trouvée.")
    print("-> Soit tu remplis la variable OPENROUTER_API_KEY dans le fichier Python,")
    print("-> soit tu définis la variable d'environnement OPENROUTER_API_KEY.")
    sys.exit(1)


def encoder_image_en_base64(chemin_image):
    """Lit le fichier image et le convertit en base64."""
    try:
        with open(chemin_image, "rb") as fichier:
            donnees_brutes = fichier.read()

        donnees_base64 = base64.b64encode(donnees_brutes).decode("utf-8")
        return donnees_base64

    except FileNotFoundError:
        print(f"Erreur : le fichier '{chemin_image}' n'existe pas.")
        print("Vérifie le chemin et relance le programme.")
        sys.exit(1)

    except Exception as e:
        print("Erreur inattendue lors de la lecture de l'image :", e)
        sys.exit(1)


def deviner_type_image(chemin_image):
    """Devine le type MIME de l'image à partir de son extension."""
    type_mime, _ = mimetypes.guess_type(chemin_image)

    if type_mime is None:
        return "image/jpeg"

    return type_mime


def construire_contenu_message_pour_cours(image_base64, type_image):
    """Construit le contenu du message envoyé à l'IA (texte + image)."""
    data_url = f"data:{type_image};base64,{image_base64}"

    contenu = [
        {
            "type": "text",
            "text": (
                "Voici une photo d'un cours (ou de notes, ou d'un tableau).\n"
                "Ta tâche :\n"
                "1) Lire le texte qui apparaît sur l'image.\n"
                "2) Résumer le contenu du cours en français simple, en 5 à 10 lignes.\n"
                "3) Organiser la réponse avec des petits titres et/ou des puces si c'est utile.\n"
                "4) Si le texte est flou ou peu lisible, le préciser dans ta réponse."
            ),
        },
        {
            "type": "image_url",
            "image_url": {
                "url": data_url,
            },
        },
    ]

    return contenu


def appeler_openrouter(api_key, contenu_message):
    """Envoie la requête au modèle d'IA via l'API OpenRouter."""
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": "amazon/nova-2-lite-v1:free",
        "messages": [
            {
                "role": "user",
                "content": contenu_message,
            }
        ],
    }

    try:
        reponse = requests.post(url, headers=headers, json=payload, timeout=60)

    except requests.exceptions.RequestException as e:
        print("Erreur de connexion à l'API OpenRouter :", e)
        sys.exit(1)

    if reponse.status_code != 200:
        print("La requête a échoué.")
        print("Code de statut HTTP :", reponse.status_code)
        print("Contenu de la réponse :")
        print(reponse.text)
        sys.exit(1)

    try:
        donnees = reponse.json()
    except json.JSONDecodeError:
        print("Erreur : impossible de décoder la réponse JSON de l'API.")
        print("Réponse brute :")
        print(reponse.text)
        sys.exit(1)

    return donnees


def extraire_resume_de_reponse(donnees_api):
    """Récupère le texte du résumé dans la réponse JSON de l'API."""
    try:
        choix = donnees_api["choices"][0]
        message = choix["message"]
        contenu = message["content"]
        return contenu

    except (KeyError, IndexError, TypeError):
        print("Erreur : la structure de la réponse de l'API n'est pas celle attendue.")
        print("Voici la réponse complète pour t'aider à comprendre :")
        print(json.dumps(donnees_api, indent=2, ensure_ascii=False))
        sys.exit(1)


def demander_mode():
    """Affiche un menu pour choisir entre image ou texte."""
    print("=== Résumé de cours avec une IA (OpenRouter) ===")
    print("Que veux-tu faire ?")
    print("1 - Résumer un cours à partir d'une IMAGE")
    print("2 - Résumer un cours à partir d'un TEXTE que tu écris")
    print()

    choix = input("Tape 1 ou 2 et appuie sur Entrée : ").strip()

    if choix not in ("1", "2"):
        print("Erreur : choix invalide. Relance le programme et tape 1 ou 2.")
        sys.exit(1)

    return choix


def demander_texte_cours():
    """Demande à l'utilisateur d'entrer le texte de son cours."""
    print("=== Saisie du texte du cours ===")
    print("Colle ou écris ton cours ci-dessous.")
    print("Quand tu as terminé, appuie sur Entrée sur une LIGNE VIDE pour finir.")
    print()

    lignes = []

    while True:
        ligne = input()
        if not ligne.strip():
            break
        lignes.append(ligne)

    texte = "\n".join(lignes)

    if not texte.strip():
        print("Erreur : aucun texte saisi. Relance le programme et entre un texte.")
        sys.exit(1)

    return texte


def construire_contenu_message_pour_texte(texte_cours):
    """Construit le contenu du message pour l'IA à partir d'un texte de cours."""
    contenu = [
        {
            "type": "text",
            "text": (
                "Voici un texte de cours.\n"
                "Ta tâche :\n"
                "1) Lire le texte du cours ci-dessous.\n"
                "2) Résumer le contenu en français simple, en 5 à 10 lignes.\n"
                "3) Organiser la réponse avec des petits titres et/ou des puces si c'est utile.\n\n"
                f"Texte du cours :\n{texte_cours}"
            ),
        }
    ]

    return contenu


def demander_chemin_image():
    """Demande à l'utilisateur le chemin de l'image."""
    chemin = input("Entre le chemin de ton image (exemple : images/cours1.jpg) : ").strip()

    if not chemin:
        print("Erreur : aucun chemin fourni. Relance le programme et entre un chemin valide.")
        sys.exit(1)

    return chemin


def main():
    """Point d'entrée principal du programme."""
    cle_api = lire_cle_api()
    choix = demander_mode()

    if choix == "1":
        chemin_image = demander_chemin_image()
        image_base64 = encoder_image_en_base64(chemin_image)
        type_image = deviner_type_image(chemin_image)
        contenu_message = construire_contenu_message_pour_cours(image_base64, type_image)
    else:
        texte_cours = demander_texte_cours()
        contenu_message = construire_contenu_message_pour_texte(texte_cours)

    donnees_api = appeler_openrouter(cle_api, contenu_message)
    resume = extraire_resume_de_reponse(donnees_api)

    print()
    print("=== Résumé généré par l'IA ===")
    print(resume)
    print("================================")


if __name__ == "__main__":
    main()

