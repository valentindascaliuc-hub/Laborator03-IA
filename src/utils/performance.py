"""Experiment comparativ intre backtracking si hill climbing pentru TSP."""

import random
import time

import matplotlib.pyplot as plt

from src.hill_climbing_tsp import rezolva_tsp_hc
from src.utils.backtracking import rezolva_tsp_backtracking


def genereaza_matrice_simetrica(n, seed=None):
    """Genereaza o matrice simetrica de distante pentru TSP.

    Args:
        n: Numarul de orase.
        seed: Seed optional pentru reproductibilitate.

    Returns:
        Matrice simetrica n x n cu valori in [1, 100] si 0 pe diagonala.
    """
    if seed is not None:
        random.seed(seed)

    matrice = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dist = random.randint(1, 100)
            matrice[i][j] = dist
            matrice[j][i] = dist
    return matrice


def masoara_timp(functie, *args, **kwargs):
    """Masoara timpul de executie al unei functii.

    Args:
        functie: Functia care va fi executata.
        *args: Argumente pozitionale.
        **kwargs: Argumente cu nume.

    Returns:
        Timpul de executie in secunde.
    """
    start = time.perf_counter()
    functie(*args, **kwargs)
    return time.perf_counter() - start


def ruleaza_experiment():
    """Ruleaza experimentul comparativ si genereaza graficul de performanta."""
    valori_n_bt = [5, 7, 8, 10, 12, 13, 14, 15]
    valori_n_hc = [5, 7, 8, 10, 12, 15, 20, 30, 50]

    timpi_bt = []
    timpi_hc = []
    valori_bt_rulati = []

    seed_baza = 42
    limita_timp_bt = 30.0
    max_n_acceptabil = None

    print(f"Prag acceptabil pentru backtracking: {limita_timp_bt:.0f} secunde\n")

    for n in valori_n_bt:
        matrice = genereaza_matrice_simetrica(n, seed=seed_baza + n)
        timp = masoara_timp(rezolva_tsp_backtracking, n, matrice)

        valori_bt_rulati.append(n)
        timpi_bt.append(timp)

        print(f"Backtracking - N={n}: {timp:.6f} sec")

        if timp < limita_timp_bt:
            max_n_acceptabil = n
        else:
            print(f"Depasire prag la N={n}. Oprim testele pentru backtracking.\n")
            break

    if max_n_acceptabil is not None:
        print(
            f"N maxim pentru care backtracking ramane sub "
            f"{limita_timp_bt:.0f} secunde: {max_n_acceptabil}"
        )
    else:
        print(
            f"Backtracking a depasit pragul de {limita_timp_bt:.0f} secunde "
            f"chiar de la prima valoare testata."
        )

    print()

    for n in valori_n_hc:
        matrice = genereaza_matrice_simetrica(n, seed=seed_baza + n)
        timp = masoara_timp(rezolva_tsp_hc, n, matrice, 20, 100)
        timpi_hc.append(timp)
        print(f"Hill Climbing - N={n}: {timp:.6f} sec")

    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    plt.plot(valori_bt_rulati, timpi_bt, marker="o", label="Backtracking")
    plt.plot(valori_n_hc, timpi_hc, marker="s", label="Hill Climbing")
    plt.xlabel("Numar orase (N)")
    plt.ylabel("Timp executie (sec)")
    plt.title("Comparatie performanta - scala liniara")
    plt.legend()
    plt.grid(True)

    plt.subplot(1, 2, 2)
    plt.semilogy(valori_bt_rulati, timpi_bt, marker="o", label="Backtracking")
    plt.semilogy(valori_n_hc, timpi_hc, marker="s", label="Hill Climbing")
    plt.xlabel("Numar orase (N)")
    plt.ylabel("Timp executie (sec, log)")
    plt.title("Comparatie performanta - scala logaritmica")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.savefig("comparare_performanta.png", dpi=200)
    plt.show()


if __name__ == "__main__":
    ruleaza_experiment()