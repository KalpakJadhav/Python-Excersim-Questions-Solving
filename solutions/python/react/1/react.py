
class InputCell:
    def __init__(self, initial_value):
        self._value = initial_value
        self.dependents = []

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if self._value != new_value:
            self._value = new_value
            update_dependents(self)

    def set_value(self, new_value):
        self.value = new_value


class ComputeCell:
    def __init__(self, inputs, compute_function):
        self.inputs = inputs
        self.compute_function = compute_function
        self.value = compute_function([cell.value for cell in inputs])
        self.callbacks = []
        self.dependents = []

        for cell in inputs:
            cell.dependents.append(self)

    def add_callback(self, callback):
        if callback not in self.callbacks:
            self.callbacks.append(callback)

    def remove_callback(self, callback):
        if callback in self.callbacks:
            self.callbacks.remove(callback)


def update_dependents(source):
    # Find all cells that depend directly or indirectly on source
    affected = []
    visited = set()

    def collect(cell):
        for dependent in cell.dependents:
            if dependent not in visited:
                visited.add(dependent)
                affected.append(dependent)
                collect(dependent)

    collect(source)

    # Recalculate cells in dependency order
    processed = set()
    changed_cells = []

    while len(processed) < len(affected):
        for cell in affected:
            if cell in processed:
                continue

            # Wait until all affected input cells are updated
            if all(
                inp not in visited or inp in processed
                for inp in cell.inputs
            ):
                new_value = cell.compute_function(
                    [inp.value for inp in cell.inputs]
                )

                if new_value != cell.value:
                    cell.value = new_value
                    changed_cells.append(cell)

                processed.add(cell)

    # Notify callbacks only after all values are stable
    for cell in changed_cells:
        for callback in cell.callbacks:
            callback(cell.value)
