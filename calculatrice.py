import math
from typing import Callable, Dict, Union

Number = Union[int, float]


# --- Fonctions de base ---
def addition(a: Number, b: Number) -> Number:
    return a + b

def soustraction(a: Number, b: Number) -> Number:
    return a - b

def multiplication(a: Number, b: Number) -> Number:
    return a * b

def division(a: Number, b: Number) -> Number:
    if b == 0:
        raise ZeroDivisionError("Division par zéro impossible.")
    return a / b


# --- Fonctions avancées ---
def exponentiation(a: Number, b: Number) -> Number:
    return a ** b

def racine_carree(a: Number, _: Number = 0) -> Number:
    # le 2e argument est ignoré (pour garder la même signature a,b)
    if a < 0:
        raise ValueError("Racine carrée d'un nombre négatif impossible (en réels).")
    return math.sqrt(a)

def logarithme(a: Number, base: Number) -> Number:
    # log(a, base) : a > 0, base > 0, base != 1
    if a <= 0:
        raise ValueError("Le logarithme nécessite un nombre strictement positif.")
    if base <= 0 or base == 1:
        raise ValueError("La base du logarithme doit être > 0 et différente de 1.")
    return math.log(a, base)


class Calculatrice:
    def __init__(self) -> None:
        # Dictionnaire: symbole -> fonction
        self.operations: Dict[str, Callable[[Number, Number], Number]] = {
            "+": addition,
            "-": soustraction,
            "*": multiplication,
            "/": division,
        }

    def add_operation(self, symbole: str, fonction: Callable[[Number, Number], Number]) -> None:
        if not isinstance(symbole, str) or len(symbole.strip()) == 0:
            raise ValueError("Le symbole d'opération doit être une chaîne non vide.")
        if not callable(fonction):
            raise TypeError("La fonction fournie doit être appelable (callable).")
        self.operations[symbole] = fonction

    def calculer(self, a: Number, symbole: str, b: Number) -> Number:
        # Vérification des types numériques (via isinstance, comme demandé)
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            print("Erreur : les valeurs d'entrée doivent être numériques (int ou float).")
            raise TypeError("Entrées non numériques.")

        # Vérification du symbole
        if symbole not in self.operations:
            print(f"Erreur : opération '{symbole}' non reconnue.")
            raise KeyError(f"Symbole invalide : {symbole}")

        try:
            return self.operations[symbole](a, b)
        except Exception as e:
            print(f"Erreur lors du calcul : {e}")
            raise


def lire_nombre(message: str) -> Number:
    """
    Lit un nombre au clavier, renvoie int/float.
    On convertit une chaîne -> nombre, puis on peut vérifier avec isinstance().
    """
    texte = input(message).strip().replace(",", ".")  # accepte "3,14"
    try:
        valeur = float(texte)
    except ValueError:
        raise TypeError("Entrée invalide : veuillez saisir un nombre.")

    # Vérification demandée (isinstance)
    if not isinstance(valeur, (int, float)):
        raise TypeError("La valeur n'est pas numérique.")

    return valeur


if __name__ == "__main__":
    calc = Calculatrice()

    # Ajout des opérations avancées via add_operation
    calc.add_operation("^", exponentiation)   # a ^ b
    calc.add_operation("sqrt", racine_carree) # sqrt(a) -> on saisit b mais ignoré
    calc.add_operation("log", logarithme)     # log(a, base)

    print("=== Calculatrice ===")
    print("Opérations disponibles :", ", ".join(calc.operations.keys()))
    print("Exemples :")
    print(" - 2 + 3")
    print(" - 10 / 2")
    print(" - 2 ^ 5")
    print(" - sqrt 9 (entrez b=0 par exemple, il sera ignoré)")
    print(" - log 8 base 2 (a=8, b=2)")
    print("Tapez 'q' pour quitter.\n")

    while True:
        op = input("Symbole d'opération (+, -, *, /, ^, sqrt, log) ou 'q' : ").strip()
        if op.lower() == "q":
            print("Au revoir !")
            break

        try:
            a = lire_nombre("Entrez le premier nombre (a) : ")
            b = lire_nombre("Entrez le second nombre (b) : ")

            resultat = calc.calculer(a, op, b)
            print(f"Résultat : {resultat}\n")

        except Exception as e:
            print(f"Une erreur est survenue : {e}\n")
