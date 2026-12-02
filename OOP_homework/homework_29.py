
class Product:
    def __init__(self, id: int, name: str, price: float):
        self.id = id
        self.name = name
        self.price = price

    def __str__(self) -> str:
        return f"{self.id} - {self.name} - {self.price} грн"

class Node:
    def __init__(self, product: Product):
        self.product = product
        self.left = None
        self.right = None

class ProductTree:
    def __init__(self):
        self.root = None

    def add_product(self, product: Product) -> bool:
        new_node = Node(product)

        if self.root is None:
            self.root = new_node
            return True

        # з кореня
        current = self.root

        while current:
            # Якщо ID менший — рухаємося ліворуч
            if product.id < current.product.id:
                if current.left is None:
                    current.left = new_node
                    return True

                current = current.left
            elif product.id > current.product.id:
                if current.right is None:
                    current.right = new_node
                    return True

                current = current.right
            else:
                return False


    def find_product(self, id: int) -> Product | None:
        current = self.root

        while current:
            if id == current.product.id:
                return current.product
            elif id < current.product.id:
                current = current.left
            else:
                current = current.right

        return None

    def contains(self, id: int) -> bool:
        return self.find_product(id) is not None

    def show_products(self) -> None:
        if self.root is None:
            print("Каталог порожній")
            return

        self._show_products(self.root)

    # товари виводяться за зростанням id
    def _show_products(self, node: Node | None) -> None:

        if node is None:
            return

        self._show_products(node.left)
        print(node.product)

        self._show_products(node.right)

    def count_products(self) -> int:
        return self._count_products(self.root)


    def _count_products(self, node: Node | None) -> int:

        if node is None:
            return 0

        return (
            1
            + self._count_products(node.left)
            + self._count_products(node.right)
        )

    # Пошук найдешевшого товару
    def find_cheapest(self) -> Product | None:

        if self.root is None:
            return None

        return self._find_cheapest(self.root, self.root.product)


    def _find_cheapest(self, node: Node | None, cheapest: Product) -> Product:

        if node is None:
            return cheapest

        if node.product.price < cheapest.price:
            cheapest = node.product

        cheapest = self._find_cheapest(node.left, cheapest)
        cheapest = self._find_cheapest(node.right, cheapest)

        return cheapest  

    # Пошук найдорожчого товару
    def find_most_expensive(self) -> Product | None:
        if self.root is None:
            return None

        return self._find_most_expensive(self.root, self.root.product)


    def _find_most_expensive(self, node: Node | None, expensive: Product) -> Product:
        if node is None:
            return expensive

        if node.product.price > expensive.price:
            expensive = node.product

        expensive = self._find_most_expensive(node.left, expensive)
        expensive = self._find_most_expensive(node.right, expensive)

        return expensive


catalog = ProductTree()

products = [
    Product(50, "Laptop", 30000),
    Product(25, "Mouse", 800),
    Product(75, "Monitor", 12000),
    Product(10, "Cable", 250),
    Product(35, "Keyboard", 1500),
    Product(60, "Headphones", 2000)
]

for product in products:
    catalog.add_product(product)

while True:

    print("\n========== КАТАЛОГ ТОВАРІВ ==========")
    print("1. Показати всі товари")
    print("2. Додати товар")
    print("3. Знайти товар за ID")
    print("4. Перевірити наявність товару")
    print("5. Знайти найдешевший товар")
    print("6. Знайти найдорожчий товар")
    print("7. Порахувати кількість товарів")
    print("0. Вийти")

    choice = input("\nОберіть дію: ")

    try:
        # всі товари
        if choice == "1":
            print("\n=== КАТАЛОГ ТОВАРІВ ===")
            catalog.show_products()

        # Додати товар
        elif choice == "2":
            product_id = int(input("Введіть ID товару: "))
            name = input("Введіть назву товару: ")
            price = float(input("Введіть ціну товару: "))

            product = Product(product_id, name, price)

            if catalog.add_product(product):
                print("Товар успішно додано")
            else:
                print("Товар з таким ID вже існує")

        # Знайти товар
        elif choice == "3":

            product_id = int(input("Введіть ID товару: "))

            product = catalog.find_product(product_id)

            if product:
                print("\nТовар знайдено:")
                print(product.name)
                print(f"Ціна: {product.price:g} грн")
            else:
                print("Товар не знайдено")

        # Перевірити наявність
        elif choice == "4":
            product_id = int(input("Введіть ID товару: "))

            if catalog.contains(product_id):
                print("Такий товар існує")
            else:
                print("Товар не знайдено")


        # Найдешевший товар
        elif choice == "5":
            product = catalog.find_cheapest()

            if product:
                print("\nНайдешевший товар:")
                print(product)
            else:
                print("Каталог порожній")

        # Найдорожчий товар
        elif choice == "6":
            product = catalog.find_most_expensive()

            if product:
                print("\nНайдорожчий товар:")
                print(product)
            else:
                print("Каталог порожній")

        # Кількість товарів
        elif choice == "7":
            total = catalog.count_products()

            print(f"Кількість товарів у каталозі: {total}")

        # Вихід
        elif choice == "0":
            print("Роботу програми завершено")
            break

        else:
            print("Невірний пункт меню")

    except ValueError:
        print("Помилка! Введіть коректні дані.")


