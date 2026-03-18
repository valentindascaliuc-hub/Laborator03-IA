"""Functii utilitare pentru citirea datelor de intrare si salvarea rezultatelor."""

from pathlib import Path


def citeste_matrice(cale_fisier):
    """Citeste o matrice de distante TSP din fisier text.

    Formatul fisierului:
        
prima linie: N
urmatoarele N linii: cate N valori intregi separate prin spatii

    Args:
        cale_fisier: Calea catre fisierul de intrare.

    Returns:
        Un tuplu (n, matrice), unde:
            
n este numarul de orase
matrice este lista de liste de dimensiune n x n

    Raises:
        FileNotFoundError: Daca fisierul nu exista.
        ValueError: Daca formatul este invalid.
    """
    path = Path(cale_fisier)
    if not path.exists():
        raise FileNotFoundError(f"Fisierul nu exista: {cale_fisier}")

    with path.open("r", encoding="utf-8") as fisier:
        linii = [linie.strip() for linie in fisier if linie.strip()]

    if not linii:
        raise ValueError("Fisierul este gol.")

    n = int(linii[0])
    if len(linii) != n + 1:
        raise ValueError("Numarul de linii nu corespunde cu N.")

    matrice = []
    for i in range(1, n + 1):
        valori = [int(x) for x in linii[i].split()]
        if len(valori) != n:
            raise ValueError(f"Linia {i} nu contine exact {n} valori.")
        matrice.append(valori)

    return n, matrice


def salveaza_rezultat(cale_fisier, traseu, cost, nume_algoritm):
    """Salveaza rezultatul unui algoritm TSP intr-un fisier text.

    Args:
        cale_fisier: Calea catre fisierul de iesire.
        traseu: Lista oraselor in ordinea vizitarii.
        cost: Costul total al traseului.
        nume_algoritm: Numele algoritmului folosit.

    Returns:
        None
    """
    with open(cale_fisier, "w", encoding="utf-8") as fisier:
        fisier.write(f"Algoritm: {nume_algoritm}\n")
        fisier.write("Traseu: " + " -> ".join(map(str, traseu)) + f" -> {traseu[0]}\n")
        fisier.write(f"Cost: {cost}\n")