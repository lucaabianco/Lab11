import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self._nodes = []
        self._edges = []
        self.G = nx.Graph()


    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        #Nodi
        self._nodes = DAO.get_all_stazioni()
        self._edges = DAO.get_tratte(year)

        self.G = nx.Graph()


        for tratta in self._edges:
            s1 = self._nodes[tratta.id_stazione1]
            s2 = self._nodes[tratta.id_stazione2]
            self.G.add_edge(s1, s2) #la funzione add_edge aggiunge un edge tra due nodi esistenti, e, se non esistono, li crea


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable_con_bfs_tree(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        tree = nx.bfs_tree(self.G, start)
        nodi_raggiungibili = list(tree.nodes)
        nodi_raggiungibili.remove(start)
        return nodi_raggiungibili

    def get_reachable_iterative(self, start):
        visitati = [start]
        da_visitare = [start]

        while len(da_visitare) > 0:
            nodo = da_visitare.pop(0)

            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    visitati.append(vicino)
                    da_visitare.append(vicino)

        visitati.remove(start)
        return visitati

    def get_reachable(self, start):
        a = self.get_reachable_con_bfs_tree(start)
        b = self.get_reachable_iterative(start)

        print(f"NetworkX: {len(a)}")
        print(f"NetworkX: {len(b)}")
        print("Risultati coincidenti:", set(a) == set(b))

        return a