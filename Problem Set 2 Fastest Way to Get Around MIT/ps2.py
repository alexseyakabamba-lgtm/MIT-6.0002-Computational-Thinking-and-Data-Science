# 6.0002 Problem Set 5
# Graph optimization
# Name:
# Collaborators:
# Time:

#
# Finding shortest paths through MIT buildings
#
import unittest
from graph import Digraph, Node, WeightedEdge

#
# Problem 2: Building up the Campus Map
# The map can be designed as a directed grapgh where
# Problem 2a: Designing your graph
#
# What do the graph's nodes represent in this problem? What
# do the graph's edges represent? Where are the distances
# represented?
#
# Answer:
# The graphs nodes represent the buildings
# The graph's edges represent the distances between buildings
# The distances are represented weights on the edges


# Problem 2b: Implementing load_map
def load_map(map_filename):
    """
    Parses the map file and constructs a directed graph

    Parameters:
        map_filename : name of the map file

    Assumes:
        Each entry in the map file consists of the following four positive
        integers, separated by a blank space:
            From To TotalDistance DistanceOutdoors
        e.g.
            32 76 54 23
        This entry would become an edge from 32 to 76.

    Returns:
        a Digraph representing the map
    """

    # TODO
    print("Loading map from file...")

    with open(map_filename) as map_file:
        # Open the map file for reading. 'with' ensures the file is closed automatically.

        mit_digraph = Digraph()
        # Create an empty directed graph object to store nodes and edges.

        for line in map_file:
            # Loop through each line in the file.

            if not line.strip():
                continue
            # Skip the line if it's blank or contains only whitespace.

            l = line.strip().split()
            # Remove leading/trailing spaces/newlines, then split into parts.
            # Example line "32 76 54 23" becomes ['32', '76', '54', '23'].

            if len(l) != 4:
                raise ValueError(f"Bad line in map_file: {line}")
            else:
                source = Node(l[0])
                destination = Node(l[1])
                total_distance = int(l[2])
                outdoor_distance = int(l[3])
            # Validate that the line has exactly 4 parts.
            # If not, raise an error. Otherwise:
            # - Create Node objects for source and destination.
            # - Convert distances from strings to integers.

            if not mit_digraph.has_node(source):
                mit_digraph.add_node(source)
            # Add the source node to the graph if it’s not already present.

            if not mit_digraph.has_node(destination):
                mit_digraph.add_node(destination)
            # Add the destination node if it’s not already present.

            edge = WeightedEdge(source, destination,
                                total_distance, outdoor_distance)
            mit_digraph.add_edge(edge)
            # Create a WeightedEdge object with the parsed values and add it to the graph.

    return mit_digraph
    # After processing all lines, return the fully constructed Digraph.


# Problem 2c: Testing load_map
# Include the lines used to test load_map below, but comment them out
# print(load_map("mit_map.txt"))

#
# Problem 3: Finding the Shortest Path using Optimized Search Method
#
# Problem 3a: Objective function
#
# What is the objective function for this problem? What are the constraints?
#
# Answer:
#

# Problem 3b: Implement get_best_path


def get_best_path(digraph, start, end, path, max_dist_outdoors, best_dist,
                  best_path):
    """
    Finds the shortest path between buildings subject to constraints.

    Parameters:
        digraph: Digraph instance
            The graph on which to carry out the search
        start: string
            Building number at which to start
        end: string
            Building number at which to end
        path: list composed of [[list of strings], int, int]
            Represents the current path of nodes being traversed. Contains
            a list of node names, total distance traveled, and total
            distance outdoors.
        max_dist_outdoors: int
            Maximum distance spent outdoors on a path
        best_dist: int
            The smallest distance between the original start and end node
            for the initial problem that you are trying to solve
        best_path: list of strings
            The shortest path found so far between the original start
            and end node.

    Returns:
        A tuple with the shortest-path from start to end, represented by
        a list of building numbers (in strings), [n_1, n_2, ..., n_k],
        where there exists an edge from n_i to n_(i+1) in digraph,
        for all 1 <= i < k and the distance of that path.

        If there exists no path that satisfies max_total_dist and
        max_dist_outdoors constraints, then return None.
    """
    # TODO

    # Initialize path if empty: [list_of_nodes, total_distance, outdoor_distance]

    # Convert start and end strings into Node objects for graph operations
    start_node = Node(start)
    end_node = Node(end)

    # Initialize path if empty: [list_of_strings, total_distance, outdoor_distance]
    if len(path) == 0:
        path = [[start], 0, 0]

    # Base case: reached destination
    if start_node == end_node:
        # return list of building numbers (strings) and total distance
        return (path[0], path[1])

    edges_to_explore = digraph.get_edges_for_node(start_node)
    i = 0

    while i < len(edges_to_explore):
        edge = edges_to_explore[i]
        i += 1

        dest_node = edge.get_destination()
        dest_str = dest_node.get_name()  # convert Node back to string for path tracking

        if dest_str not in path[0]:  # avoid cycles
            new_total = path[1] + edge.get_total_distance()
            new_outdoor = path[2] + edge.get_outdoor_distance()

            # Check outdoor constraint
            if new_outdoor <= max_dist_outdoors:
                if best_dist is None or new_total < best_dist:              # Pruning optimization
                    new_path = [path[0] + [dest_str], new_total, new_outdoor]

                    candidate = get_best_path(
                        digraph,
                        dest_str,   # pass string again for recursion
                        end,
                        new_path,
                        max_dist_outdoors,
                        best_dist,
                        best_path
                    )

                    if candidate is not None:
                        cand_path, cand_dist = candidate
                        if best_dist is None or cand_dist < best_dist:
                            best_path, best_dist = cand_path, cand_dist

    if best_path is None:
        return None
    else:
        return (best_path, best_dist)

# OR THIS:
# Initialize path if this is the first call
    if not path:
        path = [[start], 0, 0]  # [nodes, total_distance, outdoor_distance]

    # Base case: if we've reached the destination, return the full path and distance
    if start == end:
        return (path[0], path[1])

    # Explore all edges from the current node
    for edge in digraph.get_edges_for_node(Node(start)):
        dest_name = edge.get_destination().get_name()

        # Compute new totals for this branch (independent of other edges)
        new_total = path[1] + edge.get_total_distance()
        new_outdoor = path[2] + edge.get_outdoor_distance()

        # Only proceed if destination not already visited and outdoor constraint is respected
        if dest_name not in path[0] and new_outdoor <= max_dist_outdoors:
            # Extend the path with the new destination
            new_path = [path[0] + [dest_name], new_total, new_outdoor]

            # Recursive call to continue exploring from the new destination
            candidate = get_best_path(
                digraph,
                dest_name,
                end,
                new_path,
                max_dist_outdoors,
                best_dist,
                best_path
            )

            # If recursion found a valid path, compare it with the best so far
            if candidate is not None:
                candidate_path, candidate_dist = candidate
                if best_dist is None or candidate_dist < best_dist:
                    best_dist = candidate_dist
                    best_path = candidate_path

    # After exploring all edges, return the best path found (or None if none valid)
    if best_path is None:
        return None
    return (best_path, best_dist)

# Problem 3c: Implement directed_dfs


def directed_dfs(digraph, start, end, max_total_dist, max_dist_outdoors):
    """
    Finds the shortest path from start to end using a directed depth-first
    search. The total distance traveled on the path must not
    exceed max_total_dist, and the distance spent outdoors on this path must
    not exceed max_dist_outdoors.

    Parameters:
        digraph: Digraph instance
            The graph on which to carry out the search
        start: string
            Building number at which to start
        end: string
            Building number at which to end
        max_total_dist: int
            Maximum total distance on a path
        max_dist_outdoors: int
            Maximum distance spent outdoors on a path

    Returns:
        The shortest-path from start to end, represented by
        a list of building numbers (in strings), [n_1, n_2, ..., n_k],
        where there exists an edge from n_i to n_(i+1) in digraph,
        for all 1 <= i < k

        If there exists no path that satisfies max_total_dist and
        max_dist_outdoors constraints, then raises a ValueError.
    """
    # TODO
    result = get_best_path(
        digraph,
        start,
        end,
        [],
        max_dist_outdoors,
        None,
        None
    )

    if result is None:
        raise ValueError("No valid path")

    best_path, best_dist = result

    if best_dist > max_total_dist:
        raise ValueError("No valid path")

    return best_path

    # ================================================================
    # Begin tests -- you do not need to modify anything below this line
    # ================================================================


class Ps2Test(unittest.TestCase):
    LARGE_DIST = 99999

    def setUp(self):
        self.graph = load_map("mit_map.txt")

    def test_load_map_basic(self):
        self.assertTrue(isinstance(self.graph, Digraph))
        self.assertEqual(len(self.graph.nodes), 37)
        all_edges = []
        for _, edges in self.graph.edges.items():
            all_edges += edges  # edges must be dict of node -> list of edges
        all_edges = set(all_edges)
        self.assertEqual(len(all_edges), 129)

    def _print_path_description(self, start, end, total_dist, outdoor_dist):
        constraint = ""
        if outdoor_dist != Ps2Test.LARGE_DIST:
            constraint = "without walking more than {}m outdoors".format(
                outdoor_dist)
        if total_dist != Ps2Test.LARGE_DIST:
            if constraint:
                constraint += ' or {}m total'.format(total_dist)
            else:
                constraint = "without walking more than {}m total".format(
                    total_dist)

        print("------------------------")
        print("Shortest path from Building {} to {} {}".format(
            start, end, constraint))

    def _test_path(self,
                   expectedPath,
                   total_dist=LARGE_DIST,
                   outdoor_dist=LARGE_DIST):
        start, end = expectedPath[0], expectedPath[-1]
        self._print_path_description(start, end, total_dist, outdoor_dist)
        dfsPath = directed_dfs(self.graph, start, end,
                               total_dist, outdoor_dist)
        print("Expected: ", expectedPath)
        print("DFS: ", dfsPath)
        self.assertEqual(expectedPath, dfsPath)

    def _test_impossible_path(self,
                              start,
                              end,
                              total_dist=LARGE_DIST,
                              outdoor_dist=LARGE_DIST):
        self._print_path_description(start, end, total_dist, outdoor_dist)
        with self.assertRaises(ValueError):
            directed_dfs(self.graph, start, end, total_dist, outdoor_dist)

    def test_path_one_step(self):
        self._test_path(expectedPath=['32', '56'])

    def test_path_no_outdoors(self):
        self._test_path(
            expectedPath=['32', '36', '26', '16', '56'], outdoor_dist=0)

    def test_path_multi_step(self):
        self._test_path(expectedPath=['2', '3', '7', '9'])

    def test_path_multi_step_no_outdoors(self):
        self._test_path(
            expectedPath=['2', '4', '10', '13', '9'], outdoor_dist=0)

    def test_path_multi_step2(self):
        self._test_path(expectedPath=['1', '4', '12', '32'])

    def test_path_multi_step_no_outdoors2(self):
        self._test_path(
            expectedPath=['1', '3', '10', '4', '12', '24', '34', '36', '32'],
            outdoor_dist=0)

    def test_impossible_path1(self):
        self._test_impossible_path('8', '50', outdoor_dist=0)

    def test_impossible_path2(self):
        self._test_impossible_path('10', '32', total_dist=100)


if __name__ == "__main__":
    unittest.main()
