
from collections import deque


class RelativeDistance:
    def __init__(self, family_tree):
        self.family_tree = family_tree
        self.graph = {}

        # Create graph connections.
        for parent, children in family_tree.items():
            self.graph.setdefault(parent, set())

            for child in children:
                self.graph.setdefault(child, set())

                # Connect parent and child.
                self.graph[parent].add(child)
                self.graph[child].add(parent)

            # Connect siblings.
            for child in children:
                for sibling in children:
                    if child != sibling:
                        self.graph[child].add(sibling)

    def degree_of_separation(self, person_a, person_b):

        # Check whether person A exists.
        if person_a not in self.graph:
            raise ValueError("Person A not in family tree.")

        # Check whether person B exists.
        if person_b not in self.graph:
            raise ValueError("Person B not in family tree.")

        # Same person has zero separation.
        if person_a == person_b:
            return 0

        # BFS to find the shortest connection.
        queue = deque([(person_a, 0)])
        visited = {person_a}

        while queue:
            current_person, distance = queue.popleft()

            for relative in self.graph[current_person]:

                if relative == person_b:
                    return distance + 1

                if relative not in visited:
                    visited.add(relative)
                    queue.append((relative, distance + 1))

        # No connection found.
        raise ValueError(
            "No connection between person A and person B."
        )
