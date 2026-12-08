
class Zipper:
    def __init__(self, tree, parent=None, side=None):
        self.tree = tree
        self.parent = parent
        self.side = side

    @staticmethod
    def from_tree(tree):
        return Zipper(tree)

    def value(self):
        return self.tree["value"]

    def set_value(self, value):
        new_tree = {
            "value": value,
            "left": self.tree["left"],
            "right": self.tree["right"]
        }

        return Zipper(new_tree, self.parent, self.side)

    def left(self):
        if self.tree["left"] is None:
            return None

        return Zipper(self.tree["left"], self, "left")

    def set_left(self, tree):
        new_tree = {
            "value": self.tree["value"],
            "left": tree,
            "right": self.tree["right"]
        }

        return Zipper(new_tree, self.parent, self.side)

    def right(self):
        if self.tree["right"] is None:
            return None

        return Zipper(self.tree["right"], self, "right")

    def set_right(self, tree):
        new_tree = {
            "value": self.tree["value"],
            "left": self.tree["left"],
            "right": tree
        }

        return Zipper(new_tree, self.parent, self.side)

    def up(self):
        if self.parent is None:
            return None

        parent_tree = self.parent.tree.copy()

        if self.side == "left":
            parent_tree["left"] = self.tree
        else:
            parent_tree["right"] = self.tree

        return Zipper(
            parent_tree,
            self.parent.parent,
            self.parent.side
        )

    def to_tree(self):
        current = self

        while current.parent is not None:
            parent_tree = current.parent.tree.copy()

            if current.side == "left":
                parent_tree["left"] = current.tree
            else:
                parent_tree["right"] = current.tree

            current = Zipper(
                parent_tree,
                current.parent.parent,
                current.parent.side
            )

        return current.tree
