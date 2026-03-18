"""Punctul de intrare al aplicatiei TSP."""

import argparse
import time

from hill_climbing_tsp import rezolva_tsp_hc
from utils.backtracking import rezolva_tsp_backtracking
from utils.io_utils import citeste_matrice, salveaza_rezultat


def afiseaza_rezultat(nume_algoritm, traseu, cost, durata):
    """Afiseaza rezultatul unui algoritm TSP.

    Args:
        nume_algoritm: Numele algoritmului.
        traseu: Lista oraselor din traseu.
        cost: Costul total.
        durata: Timpul de executie in secunde.

    Returns:
        None
    """
    print(f"\nAlgoritm: {nume_algoritm}")
    print("Traseu:", " -> ".join(map(str, traseu)) + f" -> {traseu[0]}")
    print(f"Cost: {cost}")
    print(f"Timp executie: {durata:.6f} secunde")


def main():
    """Parseaza argumentele din linia de comanda si ruleaza algoritmul ales."""
    parser = argparse.ArgumentParser(description="Rezolvare TSP")
    parser.add_argument("fisier_intrare", help="Fisierul text cu matricea de distante")
    parser.add_argument(
        "--algoritm",
        choices=["backtracking", "hc"],
        required=True,
        help="Algoritmul folosit pentru rezolvare",
    )
    parser.add_argument(
        "--restarts",
        type=int,
        default=20,
        help="Numarul de reporniri pentru hill climbing",
    )
    parser.add_argument(
        "--save",
        help="Fisier de iesire pentru salvarea rezultatului",
    )
    args = parser.parse_args()

    n, matrice = citeste_matrice(args.fisier_intrare)

    start = time.perf_counter()

    if args.algoritm == "backtracking":
        traseu, cost = rezolva_tsp_backtracking(n, matrice)
        nume = "Backtracking"
    else:
        traseu, cost = rezolva_tsp_hc(n, matrice, reporniri=args.restarts)
        nume = "Hill Climbing Random Restarts"

    durata = time.perf_counter() - start
    afiseaza_rezultat(nume, traseu, cost, durata)

    if args.save:
        salveaza_rezultat(args.save, traseu, cost, nume)


if __name__ == "__main__":
    main()
    