import evdev
from evdev import ecodes, InputDevice
import config

device = InputDevice(config.CHEMIN_MANETTE)

# Mémoire d'état des 3 axes analogiques
etat_axes = {
    config.AXE_ACCELERATEUR: 0,
    config.AXE_FREIN_RECUL: 0,
    config.AXE_DIRECTION: 0,
}

def _normaliser_joystick(valeur):
    if abs(valeur) < config.DEADZONE_JOYSTICK:
        return 0.0
    signe = 1.0 if valeur > 0 else -1.0
    amplitude = (abs(valeur) - config.DEADZONE_JOYSTICK) / (config.VALEUR_MAX_JOYSTICK - config.DEADZONE_JOYSTICK)
    return signe * min(1.0, amplitude)

def _normaliser_gachette(valeur):
    if valeur < 50:  # Petite zone morte sur la gâchette au repos
        return 0.0
    return min(1.0, valeur / config.VALEUR_MAX_GACHETTE)

def lire_commandes():
    bouton_presse = None

    # 1. Dépiler tous les événements en attente pour éviter toute latence
    while True:
        event = device.read_one()
        if event is None:
            break

        if event.type == ecodes.EV_KEY and event.value == 1:
            if event.code == config.BTN_ARRET_URGENCE:
                etat_axes[config.AXE_ACCELERATEUR] = 0
                etat_axes[config.AXE_FREIN_RECUL] = 0
                etat_axes[config.AXE_DIRECTION] = 0
                bouton_presse = "ARRET_URGENCE"
            elif event.code == config.BTN_MODE_MANUEL:
                bouton_presse = "MODE_MANUEL"
            elif event.code == config.BTN_MODE_NOIR:
                bouton_presse = "MODE_NOIR"
            elif event.code == config.BTN_MODE_BLANC:
                bouton_presse = "MODE_BLANC"

        elif event.type == ecodes.EV_ABS and event.code in etat_axes:
            etat_axes[event.code] = event.value

    # 2. Calcul parallèle des consignes continues [-1.0 ; +1.0]
    accel = _normaliser_gachette(etat_axes[config.AXE_ACCELERATEUR])
    recul = _normaliser_gachette(etat_axes[config.AXE_FREIN_RECUL])
    avance = accel - recul  # Combiner les deux gâchettes évite tout conflit
    virage = _normaliser_joystick(etat_axes[config.AXE_DIRECTION])

    return avance, virage, bouton_presse
