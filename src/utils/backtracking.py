"""Rezolvarea TSP prin backtracking recursiv cu branch-and-bound."""

import math


def rezolva_tsp_backtracking(n, matrice):
    """Rezolva problema TSP folosind backtracking recursiv.

    Orasul de start este fixat la 0 pentru a elimina tururile echivalente
    prin rotatie.

    Args:
        n: Numarul de orase.
        matrice: Matricea de distante n x n.

    Returns:
        Un tuplu (traseu_optim, cost_minim), unde:
            - traseu_optim este lista oraselor in ordinea vizitarii
            - cost_minim este costul total minim
    """
    vizitat = [False] * n
    vizitat[0] = True

    cel_mai_bun_cost = [math.inf]
    cel_mai_bun_traseu = [[]]

    def backtrack(oras_curent, traseu_curent, cost_curent):
        """Functie recursiva interna pentru explorarea solutiilor."""
        if len(traseu_curent) == n:
            cost_total = cost_curent + matrice[oras_curent][0]
            if cost_total < cel_mai_bun_cost[0]:
                cel_mai_bun_cost[0] = cost_total
                cel_mai_bun_traseu[0] = traseu_curent[:]
            return

        for urmator in range(n):
            if vizitat[urmator]:
                continue

            cost_nou = cost_curent + matrice[oras_curent][urmator]

            if cost_nou >= cel_mai_bun_cost[0]:
                continue

            vizitat[urmator] = True
            traseu_curent.append(urmator)

            backtrack(urmator, traseu_curent, cost_nou)

            traseu_curent.pop()
            vizitat[urmator] = False

    backtrack(0, [0], 0)
    return cel_mai_bun_traseu[0], cel_mai_bun_cost[0]