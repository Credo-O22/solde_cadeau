# algorithme solde_cadeau
solde_minimum = 10000 
cadeaux = {
    "livre": 3000,
    "jeu": 6000,
    "chocolats": 2000,
    "montre de luxe": 30000,
    "ordinateur portable": 70000,
    "smartphone": 55000,
    "tablette": 40000,
    "vélo": 30000,
    "télévision": 65000,
    "console de jeux": 45000,
    "sac de luxe": 25000,
    "montre connectée": 20000,
    "appareil photo": 35000,
    "enceinte bluetooth": 15000
}
acheteur = input("Entrez votre nom : ")
solde_personne = int(input(f"Bonjour {acheteur}, combien avez-vous sur votre compte ? "))
if solde_personne >= solde_minimum:
    print("Solde suffisant  Vous pouvez acheter un cadeau.")
    print("\nVoici les cadeaux disponibles :")
    for nom, prix in cadeaux.items():
        print(f"- {nom.capitalize()} : {prix}FCFA")
    choix = input("\nQuel cadeau voulez-vous acheter ? ").strip().lower()
    if choix in cadeaux:
        prix_cadeau = cadeaux[choix]
        if solde_personne >= prix_cadeau:
            solde_personne -= prix_cadeau
            print("\n----------------------------------")
            print(f" Confirmation : {acheteur}, vous avez acheté '{choix.capitalize()}' pour {prix_cadeau}FCFA.")
            print(f" Solde restant sur votre compte : {solde_personne}FCFA")
           
            print("\n Veuillez vous rendre à la caisse pour récupérer votre colis.")
            print("----------------------------------")
        else:
            print(" Solde insuffisant pour acheter ce cadeau.")
    else:
        print(" Ce cadeau n'existe pas dans la liste des articles.")
else:
    print(f" Solde insuffisant. Vous devez avoir au moins {solde_minimum}FCFA pour pouvoir acheter un cadeau.")