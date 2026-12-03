from DirectedGraph import DirectedGraph
from AdjacencyListVertex import AdjacencyListVertex
from Edge import Edge

class AdjacencyListGraph(DirectedGraph):
    def __init__(self):
        self.vertices = []

    # Creates and adds a new vertex to the graph, provided a vertex with the
    # same label doesn't already exist in the graph.  Returns the new vertex on
    # success, None on failure.
    def add_vertex(self, new_vertex_label):
        # Create a new vertex
        new_vertex = AdjacencyListVertex(new_vertex_label)

        # Check if the vertex already exist
        for vertex in self.vertices:
            if vertex.label == new_vertex_label:
                return None

        # Append new vertex to the list
        self.vertices.append(new_vertex)
        
        return new_vertex

    # Adds a directed edge from the first to the second vertex.  If the edge
    # already exists in the graph, no change is made and False is returned.
    # Otherwise the new edge is added and True is returned.
    def add_directed_edge(self, from_vertex, to_vertex):
        # In an adjacency list, outgoing edges are stored on their source
        # vertex. If the destination is already there, this edge exists.
        if to_vertex in from_vertex.adjacent:
            return False

        from_vertex.adjacent.append(to_vertex)
        return True

    # Returns a list of edges with the specified from_vertex
    def get_edges_from(self, from_vertex):
        result = []

        for to_vertex in from_vertex.adjacent:
            result.append(Edge(from_vertex, to_vertex))

        return result

    # Returns a list of edges with the specified to_vertex
    def get_edges_to(self, to_vertex):
        result = []

        for from_vertex in self.vertices:
            if to_vertex in from_vertex.adjacent:
                result.append(Edge(from_vertex, to_vertex))

        return result

    def get_vertex(self, vertex_label):
        for vertex in self.vertices:
            if vertex.label == vertex_label:
                return vertex
        return None

    def has_edge(self, from_vertex, to_vertex):
        if to_vertex in from_vertex.adjacent:
            return True
        return False
