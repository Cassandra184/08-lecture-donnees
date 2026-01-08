"""
    Exercice sur la lecture d'un fichier avec différentes méthodes
"""
#### Imports et définition des variables globales
FILENAME = "listes.csv"

#### Fonctions secondaires


def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l = []
    with open(filename, "r", encoding="utf8") as f:
        for line in f:
            # Split sur ';' et conversion en float
            valeurs = list(map(float, line.strip().split(";")))
            l.append(valeurs)
    return l

def get_list_k(data, k):
    """retourne la k-ème liste

    Args:
        data: donnée
        k : k-ème élément

    Returns:
        list: retourne k-ème liste 
    """
    return data[k]

def get_first(l):
    """retourne le premier élément de la liste

    Args:
        l : liste

    Returns:
        list: premier élément de la liste sinon rien
    """
    return l[0] if l else None

def get_last(l):
    """retourne le dernier élément de la liste

    Args:
        l : liste

    Returns:
        list: dernier élément de la liste sinon rien
    """
    return l[-1] if l else None

def get_max(l):
    """retourne l'élément maximal de la liste

    Args:
        l : liste

    Returns:
        list:  élément max de la liste sinon rien
    """
    return max(l) if l else None

def get_min(l):
    """retourne l'élément minimal de la liste

    Args:
        l : liste

    Returns:
        list:  élément min de la liste sinon rien
    """
    return min(l) if l else None

def get_sum(l):
    """retourne la somme des éléments de la liste

    Args:
        l : liste

    Returns:
        sum: liste de la somme sinon rien
    """
    return sum(l) if l else None


#### Fonction principale


def main():
    """
    méthode pour tester
    """
    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    print(k, get_list_k(data, 37))


if __name__ == "__main__":
    main()
