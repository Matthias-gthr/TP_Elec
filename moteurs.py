import picar_4wd as fc
import config

def _borner(valeur, borne_min, borne_max):
    return max(borne_min, min(borne_max, valeur))

def piloter(avance, virage):
    """
    avance : float dans [-1.0, 1.0]
    virage : float dans [-1.0, 1.0] (négatif = gauche, positif = droite)
    """
    # Superposition (mixage différentiel) et saturation dans [-1.0, 1.0]
    gauche_norm = _borner(avance + virage, -1.0, 1.0)
    droite_norm = _borner(avance - virage, -1.0, 1.0)

    # Mise à l'échelle selon VITESSE_MANUELLE_MAX
    pwm_gauche = int(gauche_norm * config.VITESSE_MANUELLE_MAX)
    pwm_droite = int(droite_norm * config.VITESSE_MANUELLE_MAX)

    # Application simultanée sur les 4 moteurs
    fc.left_front.set_power(pwm_gauche)
    fc.left_rear.set_power(pwm_gauche)
    fc.right_front.set_power(pwm_droite)
    fc.right_rear.set_power(pwm_droite)

def stop():
    fc.stop()
