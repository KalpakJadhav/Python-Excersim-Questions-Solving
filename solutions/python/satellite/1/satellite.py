
def tree_from_traversals(preorder, inorder):

    # Check if lengths are equal
    if len(preorder) != len(inorder):
        raise ValueError("traversals must have the same length")

    # Check for duplicate elements
    if len(set(preorder)) != len(preorder) or len(set(inorder)) != len(inorder):
        raise ValueError("traversals must contain unique items")

    # Check if both contain the same elements
    if set(preorder) != set(inorder):
        raise ValueError("traversals must have the same elements")

    # Empty tree
    if not preorder:
        return {}

    # First element is the root
    root = preorder[0]

    # Find root position in inorder
    root_index = inorder.index(root)

    # Divide into left and right subtrees
    left_inorder = inorder[:root_index]
    right_inorder = inorder[root_index + 1:]

    left_preorder = preorder[1:root_index + 1]
    right_preorder = preorder[root_index + 1:]

    # Build the tree
    return {
        "v": root,
        "l": tree_from_traversals(left_preorder, left_inorder),
        "r": tree_from_traversals(right_preorder, right_inorder)
    }
