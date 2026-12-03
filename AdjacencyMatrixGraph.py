from DirectedGraph import DirectedGraph

class AdjacencyMatrixGraph(DirectedGraph):
    def __init__(self):
        self.vertices = []

        # If self.matrix_rows[X][Y] is true, then an edge exists from
        # self.vertices[X] to self.vertices[Y]
        self.matrix_rows = []

    # Creates and adds a new vertex to the graph, provided a vertex with the
    # same label doesn't already exist in the graph.  Returns the new vertex on
    # success, None on failure.
    def add_vertex(self, new_vertex_label):
        # TODO: Type your code here
        return None

    # Adds a directed edge from the first to the second vertex.  If the edge
    # already exists in the graph, no change is made and False is returned.
    # Otherwise the new edge is added and True is returned.
    def add_directed_edge(self, from_vertex, to_vertex):
        # TODO: Type your code here
        return False

    # Returns a list of edges with the specified from_vertex
    def get_edges_from(self, from_vertex):
        # TODO: Type your code here
        return []

    # Returns a list of edges with the specified to_vertex
    def get_edges_to(self, to_vertex):
        # TODO: Type your code here
        return []

    # Returns a vertex with a matching label, or None if no such vertex exists
    def get_vertex(self, vertex_label):
        # TODO: Type your code here
        return None

    # Returns True if this graph has an edge from from_vertex to to_vertex
    def has_edge(self, from_vertex, to_vertex):
        # TODO: Type your code here
        return False