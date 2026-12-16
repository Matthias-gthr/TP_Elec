import time
from modules import moteurs, manette

moteurs.stop()
print("Prêt !")

try:
    while True:
        avance, virage, bouton = manette.lire_commandes()

        if bouton == "ARRET_URGENCE":
            moteurs.stop()
            print("Arrêt d'urgence déclenché")
        else:
            moteurs.piloter(avance, virage)

        time.sleep(0.01)

except KeyboardInterrupt:
    print("\nArrêt du programme.")
finally:
    moteurs.stop()
