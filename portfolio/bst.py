class Node:
    def __init__(self, key):
        self.key = key
        self.left = self.right = None


def insert(root, key):
    if root is None:
        return Node(key)
    # Ardıcıl açarlarda ağac çox dərin ola bilər.
    node = root
    while key != node.key:
        if key < node.key:
            if node.left is None:
                node.left = Node(key)
                break
            node = node.left
        else:
            if node.right is None:
                node.right = Node(key)
                break
            node = node.right
    return root


def contains(root, key):
    while root is not None:
        if key == root.key:
            return True
        if key < root.key:
            root = root.left
        else:
            root = root.right
    return False


if __name__ == "__main__":
    tree = None
    for value in [8, 3, 10, 6]:
        tree = insert(tree, value)
    print(contains(tree, 6), contains(tree, 7))
