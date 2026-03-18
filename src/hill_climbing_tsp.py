"""Rezolvarea TSP cu hill climbing random restarts folosind simpleai."""

import random

from simpleai.search import SearchProblem
from simpleai.search.local import hill_climbing_random_restarts


class TSPHillClimbing(SearchProblem):
    """Modelare TSP ca problema de cautare locala pentru simpleai.

    Starea este reprezentata ca un tuplu de indici de orase ce indica
    ordinea de vizitare. Functia value maximizeaza negativul costului
    total, ceea ce corespunde minimizarii costului.
    """

    def __init__(self, matrice):
        """Initializeaza problema TSP.

        Args:
            matrice: Matricea de distante n x n.
        """
        self.matrice = matrice
        self.n = len(matrice)
        stare_initiala = tuple(range(self.n))
        super().__init__(initial_state=stare_initiala)

    def actions(self, state):
        """Genereaza vecinii prin mutari de tip 2-opt.

        Args:
            state: Starea curenta, reprezentata ca tuplu.

        Returns:
            O lista de actiuni, fiecare actiune fiind un tuplu (i, j)
            ce semnifica inversarea segmentului [i, j].
        """
        actiuni = []
        for i in range(1, self.n - 1):
            for j in range(i + 1, self.n):
                actiuni.append((i, j))
        return actiuni

    def result(self, state, action):
        """Aplica o mutare 2-opt asupra starii curente.

        Args:
            state: Starea curenta.
            action: Actiunea de forma (i, j).

        Returns:
            Noua stare dupa inversarea segmentului.
        """
        i, j = action
        stare_noua = list(state)
        stare_noua[i : j + 1] = reversed(stare_noua[i : j + 1])
        return tuple(stare_noua)

    def value(self, state):
        """Evalueaza calitatea unei stari.

        simpleai maximizeaza aceasta functie, deci returnam negativul
        costului total al turului.

        Args:
            state: Starea evaluata.

        Returns:
            Negativul costului total al turului.
        """
        return -self.calculeaza_cost(state)

    def generate_random_state(self):
        """Genereaza o stare initiala aleatoare pentru random restarts.

        Orasul 0 ramane fix pe prima pozitie pentru a evita permutatii
        echivalente prin rotatie.

        Returns:
            O stare aleatoare valida, reprezentata ca tuplu.
        """
        orase = list(range(1, self.n))
        random.shuffle(orase)
        return tuple([0] + orase)

    def calculeaza_cost(self, state):
        """Calculeaza costul total al turului.

        Args:
            state: Turul TSP reprezentat ca tuplu/lista de orase.

        Returns:
            Costul total al ciclului.
        """
        cost = 0
        for i in range(len(state) - 1):
            cost += self.matrice[state[i]][state[i + 1]]
        cost += self.matrice[state[-1]][state[0]]
        return cost


def rezolva_tsp_hc(n, matrice, reporniri=20, iteratii=100):
    """Rezolva TSP folosind hill climbing cu reporniri aleatorii.

    Args:
        n: Numarul de orase.
        matrice: Matricea de distante n x n.
        reporniri: Numarul de reporniri aleatorii.
        iteratii: Limita de iteratii per repornire.

    Returns:
        Un tuplu (traseu, cost).
    """
    if n <= 0:
        return [], 0

    problema = TSPHillClimbing(matrice)
    rezultat = hill_climbing_random_restarts(
        problema,
        restarts_limit=reporniri,
        iterations_limit=iteratii,
    )

    traseu = list(rezultat.state)
    cost = problema.calculeaza_cost(rezultat.state)
    return traseu, cost