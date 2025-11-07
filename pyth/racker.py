# Pour les rackers
import os

# === Demander les informations ===
def prendre_commande(utilisateur_actuel):
    try:
        with open("reponses_rackeur.txt", "a", encoding="utf-8") as fichier:
            while True:
                rack = input("Que voulez-vous ? (entrer un point '.' quand vous avez fini) ")

                if rack.lower() == ".":
                    break

                # === Formatage de la réponse ===
                reponse_formatee = f"Rackeur, {utilisateur_actuel} : {rack}\n"

                # === Sauvegarde immédiate dans le fichier ===
                fichier.write(reponse_formatee)

        # === Fin de la boucle ===
        print("\n✓ Vos réponses ont été enregistrées dans 'reponses_rackeur.txt'.")
        print("📁 Emplacement :", os.path.abspath("reponses_rackeur.txt"))

    except Exception as e:
        print("\n❌ Une erreur est survenue :", e)




