from DirectedGraph import DirectedGraph
from Vertex import Vertex
from Edge import Edge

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
        # Create a new vertex
        new_vertex = Vertex(new_vertex_label)

        # Check if the vertex already exist
        for vertex in self.vertices:
            if vertex.label == new_vertex_label:
                return None
            
        # Add the vertex to the graph
        # add to the vertices list first
        self.vertices.append(new_vertex)

        # Add a new row to the graph
        new_row = [0 for _ in range(len(self.vertices))]
        self.matrix_rows.append(new_row)

        # Add a new 0 to each row already in the graph to keep it square
        for row in self.matrix_rows:
            row.append(0)

        return new_vertex

    # Adds a directed edge from the first to the second vertex.  If the edge
    # already exists in the graph, no change is made and False is returned.
    # Otherwise the new edge is added and True is returned.
    def add_directed_edge(self, from_vertex, to_vertex):
        # Check to see if the edge already exists
        if self.has_edge(from_vertex, to_vertex):
            return False

        # Find the index of both vertexs
        for index in range(len(self.vertices)):
            if self.vertices[index] == from_vertex:
                from_vertex_index = index
        
        for index in range(len(self.vertices)):
            if self.vertices[index] == to_vertex:
                to_vertex_index = index

        # Create a new edge
        self.matrix_rows[from_vertex_index][to_vertex_index] = 1

        return True

    # Returns a list of edges with the specified from_vertex
    def get_edges_from(self, from_vertex):
        # Create an empty list that will be returned
        edges_from_list = []

        from_vertex_index = None

        # Find the index of the vertex
        for index in range(len(self.vertices)):
            if self.vertices[index] == from_vertex:
                from_vertex_index = index
                break

        if from_vertex_index is None:
            return edges_from_list

        # Grab the row that we will walk through
        current_row = self.matrix_rows[from_vertex_index]

        # Walk through the length of the row and if the column
        # is 1 then we know we have an edge and we append the 
        # vertices at that column
        for column in range(len(current_row)):
            if current_row[column] == 1:
                to_vertex = self.vertices[column]
                edges_from_list.append(Edge(from_vertex, to_vertex))

        # Return the list of edges
        return edges_from_list

    # Returns a list of edges with the specified to_vertex
    def get_edges_to(self, to_vertex):
        # Create an empty list that will be returned
        edges_to_list = []

        to_vertex_index = None

        # Find the index of the vertex
        for index in range(len(self.vertices)):
            if self.vertices[index] == to_vertex:
                to_vertex_index = index
                break

        if to_vertex_index is None:
            return edges_to_list
        
        for row_index in range(len(self.matrix_rows)):
            if self.matrix_rows[row_index][to_vertex_index] == 1:
                from_vertex = self.vertices[row_index]
                edges_to_list.append(Edge(from_vertex, to_vertex))
        
        # Return the list of edges
        return edges_to_list

    # Returns a vertex with a matching label, or None if no such vertex exists
    def get_vertex(self, vertex_label):
        # Walk through each vertex looking to see if the label matches
        for vertex in self.vertices:
            if vertex.label == vertex_label:
                return vertex

        # Return None if it's not found
        return None

    # Returns True if this graph has an edge from from_vertex to to_vertex
    def has_edge(self, from_vertex, to_vertex):
        # First search the vertices list for the index of each vertex
        for index in range(len(self.vertices)):
            if self.vertices[index] == from_vertex:
                from_vertex_index = index

        for index in range(len(self.vertices)):
            if self.vertices[index] == to_vertex:
                to_vertex_index = index

        if self.matrix_rows[from_vertex_index][to_vertex_index] == 1:
            return True
        else:
            return False