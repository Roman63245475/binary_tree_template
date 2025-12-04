class Node:
    def __init__(self, data):
        self.__data = data
        self.left = self.right = None

    def get_data(self):
        return self.__data

    def set_data(self, data):
        self.__data = data


class Tree:
    def __init__(self):
        self.root = None

    def __find(self, node:Node, parent, value):
        if node is None:
            return None, parent, False
        if value == node.get_data():
            return node, parent, True
        if value < node.get_data():
            if node.left:
                return self.__find(node.left, node, value)
        if value > node.get_data():
            if node.right:
                return self.__find(node.right, node, value)

        return node, parent, False

    def append(self, obj:Node):
        if self.root is None:
            self.root = obj
            return obj

        knot, parent, flag_find = self.__find(self.root, None, obj.get_data())
        if not flag_find and knot:
            if obj.get_data() < knot.get_data():
                knot.left = obj
            else:
                knot.right = obj

            return obj


    def show_tree(self, node):
        if node is None:
            return

        self.show_tree(node.left)
        print(node.get_data())
        self.show_tree(node.right)


    def __del_leaf(self, knot:Node, parent:Node):
        if parent.left == knot:
            parent.left = None
        elif parent.right == knot:
            parent.right = None


    def __del_one_child(self, knot:Node, parent:Node):
        child = knot.left if knot.left else knot.right
        if parent.left == knot:
            parent.left = child
        else:
            parent.right = child

    def del_node(self, key):
        knot, parent, flag = self.__find(self.root, None, key)
        if not flag:
            return None

        if knot.left is None and knot.right is None:
            self.__del_leaf(knot, parent)
        elif knot.left is None or knot.right is None:
            self.__del_one_child(knot, parent)
        else:
            minimal_knot, parent_of = self.__find_min(knot.right, knot)
            knot.set_data(minimal_knot.get_data())
            self.__del_one_child(minimal_knot, parent_of)

    def __find_min(self, knot:Node, parent):
        if knot.left:
            self.__find_min(knot.left, knot)
        else:
            return knot, parent

    def show_in_width(self, node:Node):
        if node is None:
            return
        v = [node]
        while v:
            vn = []
            for i in v:
                print(i.get_data(), end=' ')
                if i.left:
                    vn.append(i.left)
                if i.right:
                    vn.append(i.right)
            print()
            v = vn


v = [10, 5, 7, 16, 13, 2, 20]
t = Tree()
for i in v:
    t.append(Node(i))

t.del_node(5)
t.show_in_width(t.root)
#t.show_tree(t.root)


