import networkx as nx
from database.dao import DAO
from collections import deque


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._mappa_stazioni = {}

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear()
        self._mappa_stazioni.clear()

        stazioni = DAO.get_stazioni_by_year(year)
        for s in stazioni:
            self._mappa_stazioni[s.id] = s
        self.G.add_nodes_from(stazioni)

        tratte = DAO.get_tratte_by_year(year)
        for t in tratte:
            self.G.add_edge(self._mappa_stazioni[t["id_stazione1"]], self._mappa_stazioni[t["id_stazione2"]])

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return self.G.degree[node]

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.
        """
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_dfs_tree(start)
        c = self.get_reachable_iterative(start)
        d = self.get_reachable_recursive(start)

        return d

    def get_reachable_bfs_tree(self, start):
        tree = nx.bfs_tree(self.G, start)
        nodes = list(tree.nodes)
        nodes.remove(start)
        return nodes

    def get_reachable_dfs_tree(self, start):
        tree = nx.dfs_tree(self.G, start)
        nodes = list(tree.nodes)
        nodes.remove(start)
        return nodes

    def get_reachable_iterative(self, start):
        visitati = []
        da_visitare = deque([start])
        while da_visitare:
            nodo_corrente = da_visitare.popleft()
            if nodo_corrente not in visitati:
                visitati.append(nodo_corrente)
                for vicino in self.G.neighbors(nodo_corrente):
                    if vicino not in visitati and vicino not in da_visitare:
                        da_visitare.append(vicino)
        visitati.remove(start)
        return visitati

    def get_reachable_recursive(self, start):
        visitati = []
        self.ricorsione(start, visitati)
        visitati.remove(start)
        return visitati

    def ricorsione(self, nodo, visitati):
        visitati.append(nodo)
        for vicino in self.G.neighbors(nodo):
            if vicino not in visitati:
                self.ricorsione(vicino, visitati)