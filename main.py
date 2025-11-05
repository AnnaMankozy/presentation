class Node:
    def __init__(self, name, course, grade):
        self.name = name
        self.course = course
        self.grade = grade
        self.left = None
        self.right = None


class StudentBST:
    def __init__(self):
        self.root = None

    def tree_insert(self, name, course, grade):
        self.root = self._tree_insert(self.root, name, course, grade)

    def _tree_insert(self, node, name, course, grade):
        if node is None:
            return Node(name, course, grade)
        if name < node.name:
            node.left = self._tree_insert(node.left, name, course, grade)
        elif name > node.name:
            node.right = self._tree_insert(node.right, name, course, grade)
        return node

    def tree_search(self, name):
        return self._tree_search(self.root, name)

    def _tree_search(self, node, name):
        if node is None:
            return None
        if name == node.name:
            return node
        elif name < node.name:
            return self._tree_search(node.left, name)
        else:
            return self._tree_search(node.right, name)

    def tree_delete(self, name):
        self.root, deleted = self._tree_delete(self.root, name)
        return deleted

    def _tree_delete(self, node, name):
        if node is None:
            return None, False 

        if name < node.name:
            node.left, deleted = self._tree_delete(node.left, name)
        elif name > node.name:
            node.right, deleted = self._tree_delete(node.right, name)
        else:
    
            if node.left is None:
                return node.right, True
            elif node.right is None:
                return node.left, True

            min_node = self._find_min(node.right)
            node.name, node.course, node.grade = min_node.name, min_node.course, min_node.grade
            node.right, _ = self._tree_delete(node.right, min_node.name)
            return node, True

        return node, deleted

    def _find_min(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def inorder(self):
        if not self.root:
            print("Дерево порожнє.")
        else:
            print("\nСписок студентів:")
            self._inorder(self.root)

    def _inorder(self, node):
        if node:
            self._inorder(node.left)
            print(f"{node.name}: курс {node.course}, середній бал {node.grade}")
            self._inorder(node.right)



def main():
    tree = StudentBST()

    while True:
        print("\nМЕНЮ")
        print("1. Додати студента")
        print("2. Пошук студента")
        print("3. Видалити студента")
        print("4. Показати всіх студентів")
        print("0. Вихід")

        choice = input("Ваш вибір: ")

        if choice == "1":
            name = input("Введіть ПІБ: ")
            course = input("Введіть курс: ")
            grade = input("Введіть середній бал: ")
            tree.tree_insert(name, course, grade)
            print(f"{name} додано до дерева.")

        elif choice == "2":
            name = input("Введіть ПІБ для пошуку: ")
            found = tree.tree_search(name)
            if found:
                print(f"Знайдено: {found.name}, курс {found.course}, середній бал {found.grade}")
            else:
                print("Студента не знайдено.")

        elif choice == "3":
            name = input("Введіть ПІБ для видалення: ")
            deleted = tree.tree_delete(name)
            if deleted:
                print(f"{name} видалено з дерева.")
            else:
                print("Студента з таким ПІБ не знайдено.")

        elif choice == "4":
            tree.inorder()

        elif choice == "0":
            print("Вихід з програми.")
            break
        else:
            print("Невірний вибір. Спробуйте ще раз.")


if __name__ == "__main__":
    main()

