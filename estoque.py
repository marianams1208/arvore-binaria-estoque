class Node:
    def __init__(self, content):
        self.left = None
        self.right = None
        self.content = content


class Tree:
    def __init__(self):
        self.root = None

    def add(self, content, root=None):

        if self.root is None:
            self.root = Node(content)
            return

        if root is None:
            root = self.root

        if content.lower() > root.content.lower():
            if root.right is None:
                root.right = Node(content)
            else:
                self.add(content, root.right)
        else:
            if root.left is None:
                root.left = Node(content)
            else:
                self.add(content, root.left)

    def search(self, content, root=None):
        if self.root is None:
            return False

        if root is None:
            root = self.root

        if content.lower() == root.content.lower():
            return True

        elif content.lower() > root.content.lower():
            if root.right is None:
                return False
            return self.search(content, root.right)

        else:
            if root.left is None:
                return False
            return self.search(content, root.left)

    def delete(self, content):
        if self.search(content):
            self.root = self._delete(self.root, content)
            return True
        else:
            return False

    def _delete(self, root, content):

        if root is None:
            return root

        if content.lower() < root.content.lower():
            root.left = self._delete(root.left, content)

        elif content.lower() > root.content.lower():
            root.right = self._delete(root.right, content)

        else:
            if root.left is None and root.right is None:
                return None

            elif root.left is None:
                return root.right

            elif root.right is None:
                return root.left

            else:
                menor = self.menor_valor(root.right)
                root.content = menor.content
                root.right = self._delete(root.right, menor.content)

        return root

    def menor_valor(self, root):
        atual = root

        while atual.left is not None:
            atual = atual.left

        return atual

    def em_ordem(self, root=None):
        if self.root is None:
            print("Estoque vazio.")
            return

        if root is None:
            root = self.root

        if root.left is not None:
            self.em_ordem(root.left)

        print(root.content)

        if root.right is not None:
            self.em_ordem(root.right)

    def pre_ordem(self, root=None):
        if self.root is None:
            print("Estoque vazio.")
            return

        if root is None:
            root = self.root

        print(root.content)

        if root.left is not None:
            self.pre_ordem(root.left)

        if root.right is not None:
            self.pre_ordem(root.right)

    def pos_ordem(self, root=None):
        if self.root is None:
            print("Estoque vazio.")
            return

        if root is None:
            root = self.root

        if root.left is not None:
            self.pos_ordem(root.left)

        if root.right is not None:
            self.pos_ordem(root.right)

        print(root.content)


tree = Tree()

tree.add("Kit Motor CG 150")
tree.add("Bateria Biz 125")
tree.add("Pastilha de Freio")
tree.add("Cabo de Embreagem")
tree.add("Relação Titan 160")
tree.add("Lona de Freio")
tree.add("Amortecedor Fan 160")
tree.add("Pneu Traseiro")
tree.add("Retentor de Bengala")


while True:
    print("\n========== SISTEMA DE ESTOQUE - MOTOPEÇAS ==========")
    print("1 - Cadastrar nova peça")
    print("2 - Buscar peça")
    print("3 - Listar peças em ordem alfabética")
    print("4 - Listar peças em pré-ordem")
    print("5 - Listar peças em pós-ordem")
    print("6 - Remover peça")
    print("0 - Sair")
    print("====================================================")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        peca = input("Digite o nome da peça que deseja cadastrar: ")

        if peca.strip() == "":
            print("Nome inválido. Digite o nome da peça.")
        else:
            tree.add(peca)
            print(f"Peça '{peca}' cadastrada com sucesso.")

    elif opcao == "2":
        peca = input("Digite o nome da peça que deseja buscar: ")

        if tree.search(peca):
            print(f"A peça '{peca}' foi encontrada no estoque.")
        else:
            print(f"A peça '{peca}' não foi encontrada no estoque.")

    elif opcao == "3":
        print("\nPEÇAS EM ORDEM ALFABÉTICA:")
        tree.em_ordem()

    elif opcao == "4":
        print("\nPEÇAS EM PRÉ-ORDEM:")
        tree.pre_ordem()

    elif opcao == "5":
        print("\nPEÇAS EM PÓS-ORDEM:")
        tree.pos_ordem()

    elif opcao == "6":
        peca = input("Digite o nome da peça que deseja remover: ")

        if tree.delete(peca):
            print(f"Peça '{peca}' removida com sucesso.")
        else:
            print(f"A peça '{peca}' não foi encontrada no estoque.")

    elif opcao == "0":
        print("Sistema finalizado.")
        break

    else:
        print("Opção inválida. Tente novamente.")
