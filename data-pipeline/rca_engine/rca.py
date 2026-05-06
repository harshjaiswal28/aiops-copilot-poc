import networkx as nx

class RCAEngine:
    def __init__(self):
        self.graph = nx.DiGraph()

        # define service dependencies
        self.graph.add_edges_from([
            ("api", "payment"),
            ("payment", "inventory")
        ])

    def find_root_cause(self, anomalies):
        """
        anomalies = {
            "api": False,
            "payment": True,
            "inventory": True
        }
        """

        scores = {}

        for node in self.graph.nodes:
            score = 0

            if anomalies.get(node):
                score += 1

            for child in self.graph.successors(node):
                if anomalies.get(child):
                    score += 0.5

            scores[node] = score

        # highest score = root cause
        return max(scores, key=scores.get)