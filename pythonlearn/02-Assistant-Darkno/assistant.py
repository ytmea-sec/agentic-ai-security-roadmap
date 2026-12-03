import time

print("\n=========  DARKNO ASSISTANT =======")
print("")
print("Initialisation....")
time.sleep(2)

nom = input("\nC'est quoi ton nom : ").upper()
time.sleep(1)
print(f"Salut {nom}, Moi c'est Darkno ( Ton assistant )")
time.sleep(2)

humeur = input("\ntu vas bien aujourd'hui ? ( oui - non ) : ")
time.sleep(1)

if humeur == "oui":
    print(f"Super {nom} ! On va coder ensemble .")
else :
    print(f"T'inquiete pas {nom} ! On va coder pour oublier cela.")

time.sleep(1)
print("")
print("CHOISIS UNE MISSION :")
time.sleep(0.6)
print("1 - Devenir Hacker")
time.sleep(0.6)
print("2 - Devenir Riche ")
time.sleep(0.6)
print("3 - Devenir Legende")

time.sleep(1)
choix = input("\nTu choisis quoi ( 1 - 2 - 3 ) : ")
time.sleep(1)
if choix == "1":
    print("Bon choix ! Demain on commence le Hacking")
elif choix == "2":
    print("Il faut coder tous les jours . Pas d'excuse")
else:
    print("Alors abonne toi ! C'est avec Darkno que tu le seras\n")

time.sleep(1.5)
print("\nMerci d'avoir utilise ''L'ASSISTANT DARKNO.''\n")
