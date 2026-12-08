
class Record:
    def __init__(self, record_id, parent_id):
        self.record_id = record_id
        self.parent_id = parent_id


class Node:
    def __init__(self, node_id):
        self.node_id = node_id
        self.children = []


def BuildTree(records):
    if not records:
        return None

    records.sort(key=lambda record: record.record_id)

    # Check that record IDs are consecutive and start at zero.
    for index, record in enumerate(records):
        if record.record_id != index:
            raise ValueError("Record id is invalid or out of order.")

    # Validate parent IDs.
    for record in records:
        if record.parent_id == record.record_id:
            if record.record_id != 0:
                raise ValueError(
                    "Only root should have equal record and parent id."
                )
        elif record.parent_id > record.record_id:
            raise ValueError(
                "Node parent_id should be smaller than its record_id."
            )

    # Validate the root.
    if records[0].parent_id != 0:
        raise ValueError(
            "Node parent_id should be smaller than its record_id."
        )

    # Create all nodes.
    nodes = {
        record.record_id: Node(record.record_id)
        for record in records
    }

    # Connect children to their parents.
    for record in records[1:]:
        nodes[record.parent_id].children.append(
            nodes[record.record_id]
        )

    return nodes[0]

