# from http.server import BaseHTTPRequestHandler, HTTPServer


# class Handler(BaseHTTPRequestHandler):

#     def do_GET(self):
#         self.send_response(200)
#         self.send_header("Content-type", "text/plain; charset=utf-8")
#         self.end_headers()

#         self.wfile.write("Hello from python".encode("utf-8"))


# server = HTTPServer(("localhost", 8000), Handler)

# print("Server running at http://localhost:8000")

# server.serve_forever()


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def __str__(self) -> str:
        return str(self.data)


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def show_tree(self, node):
        if node is None:
            return
        self.show_tree(node.left)
        print(node.data, end=" ")
        self.show_tree(node.right) 

    def count_node(self, node):
        if node is None:
            return 0 
        return 1 + self.count_node(node.left) + self.count_node(node.right)
    
    def find_min(self):
        if self.root is None:
            return None

        current = self.root

        while current.left:
            current = current.left

        return current.data  

    def find_max(self):
        if self.root is None:
            return None

        current = self.root

        while current.right:
            current = current.right

        return current.data  
# Перевірка наявності елемента
    def contains(self, data):
        current = self.root

        while current:
            if data == current.data:
                return True

            elif data < current.data:
                current = current.left

            else:
                current = current.right

        return False   

    def sum_nodes(self, node):
        if node is None:
            return 0

        return node.data + self.sum_nodes(node.left) + self.sum_nodes(node.right)

    def insert(self, data):
        new_node = Node(data)
        if self.root is None:
            self.root = new_node
            return True

        current = self.root

        while current:
            if data < current.data: 
                if current.left is None:
                    current.left = new_node
                    return True

                current = current.left

            elif data > current.data:
                if current.right is None:
                    current.right = new_node
                    return True
                current = current.right
            else:
                return False

tree = BinarySearchTree()
numbers = [50, 30, 70, 20, 40, 60, 80]

for number in numbers:
    tree.insert(number)

print("Дерево:")
tree.show_tree(tree.root)

print("\nКількість вузлів:", tree.count_node(tree.root))

print("Мінімальне значення:", tree.find_min())

print("Максимальне значення:", tree.find_max())

print("Чи є число 40:", tree.contains(40))
print("Чи є число 100:", tree.contains(100))

print("Сума всіх вузлів:", tree.sum_nodes(tree.root))



# tree = BinarySearchTree()
# for number in [50,30,70,20,40,60,80]:
#     tree.insert(number) 

# print(tree.insert(35))                              
    
# root = Node(10)  
# root.left = Node(5)
# root.right = Node(20)

# root.left.left = Node(3)
# root.right.right = Node(7)

# print(f"\t\t\t{root.data}")
# print(f"\t\t{root.left.data} \t\t{root.right.data}")



class Product:
    def __init__(self, id, name, price, quantity):
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"{self.id}\nName: {self.name}, price: {self.price}, count: {self.quantity}"


class Node:
    def __init__(self, product):
        self.product = product
        self.left = None
        self.right = None

    def __str__(self) -> str:
        return str(self.product) 

class ProductCatalog:
    def __init__(self):
        self.root = None

    def add_product(self, product):
        # Створюємо новий вузол із товаром
        new_node = Node(product)

        # Перевіряємо, чи порожнє дерево
        if self.root is None:
            self.root = new_node
            return True

        # Починаємо пошук місця для нового товару з кореня
        current = self.root

        # Переходимо по дереву, поки не знайдемо вільне місце
        while current:

            # Якщо ID нового товару менший за ID поточного вузла
            if product.id < current.product.id:

                # Перевіряємо, чи вільне ліве місце
                if current.left is None:
                    current.left = new_node
                    return True

                # Якщо місце зайняте, переходимо до лівого вузла
                current = current.left

            # Якщо ID нового товару більший за ID поточного вузла
            elif product.id > current.product.id:

                # Перевіряємо, чи вільне праве місце
                if current.right is None:
                    current.right = new_node
                    return True

                # Якщо місце зайняте, переходимо до правого вузла
                current = current.right

            # Якщо ID однакові, товар не додаємо
            else:
                return False  

    def find_product(self, product_id):
    # Починаємо пошук із кореня дерева
        current = self.root

        # Поки поточний вузол існує
        while current:

            # Якщо ID знайдено — повертаємо товар
            if product_id == current.product.id:
                return current.product

            # Якщо шуканий ID менший — переходимо ліворуч
            elif product_id < current.product.id:
                current = current.left

            # Якщо шуканий ID більший — переходимо праворуч
            else:
                current = current.right

        # Якщо товар не знайдено
        return None        

    
    def contains(self, product_id):
        # Шукаємо товар за ID
        product = self.find_product(product_id)

        # Якщо товар знайдено — повертаємо True
        if product is not None:
            return True

        # Якщо товар не знайдено — повертаємо False
        return False

    def _show_products(self, node):
        # Якщо вузол відсутній — завершуємо метод
        if node is None:
            return

        # Виводимо товари з лівого піддерева
        self._show_products(node.left)

        # Виводимо поточний товар
        print(node.product)

        # Виводимо товари з правого піддерева
        self._show_products(node.right)   

    def show_catalog(self):
        # Перевіряємо, чи порожній каталог
        if self.root is None:
            print("Каталог порожній")
            return

        # Запускаємо рекурсивний обхід дерева
        self._show_products(self.root)


    def _show_products(self, node):
        # Якщо вузол відсутній — завершуємо рекурсію
        if node is None:
            return

        # Переходимо до лівого піддерева
        self._show_products(node.left)

        # Виводимо поточний товар
        print(node.product)

        # Переходимо до правого піддерева
        self._show_products(node.right)


    def count_products(self) -> int:
        return self._count_products(self.root)


    def _count_products(self, node) -> int:
        if node is None:
            return 0

        return (
            1
            + self._count_products(node.left)
            + self._count_products(node.right)
        )  
      
    def update_quantity(self, product_id: int, new_quantity: int) -> bool:
        product = self.find_product(product_id)

        if product is None:
            print("Товар не знайдено")
            return False

        # чи кількість не від'ємна
        if new_quantity < 0:
            print("Кількість не може бути від'ємною")
            return False

        product.quantity = new_quantity

        print("Кількість товару успішно оновлено")
        return True

    def update_price(self, product_id: int, new_price: float) -> bool:
        product = self.find_product(product_id)

        if product is None:
            print("Товар не знайдено")
            return False

        if new_price < 0:
            print("Ціна не може бути від'ємною")
            return False

        product.price = new_price

        print("Ціну товару успішно оновлено")
        return True

catalog = ProductCatalog()


print("=== ДОДАВАННЯ ТОВАРІВ ===")

print(catalog.add_product(Product(50, "Laptop", 30000, 5)))
print(catalog.add_product(Product(30, "Mouse", 500, 10)))
print(catalog.add_product(Product(70, "Keyboard", 1200, 7)))
print(catalog.add_product(Product(20, "Monitor", 8000, 3)))
print(catalog.add_product(Product(40, "Phone", 15000, 4)))

# 2. Перевіряємо пошук товару
print("\n=== ПОШУК ТОВАРУ ===")

product = catalog.find_product(40)

if product:
    print("Товар знайдено:")
    print(product)
else:
    print("Товар не знайдено")

# 3. Перевіряємо contains()
print("\n=== ПЕРЕВІРКА НАЯВНОСТІ ===")

print("Товар з ID 50:", catalog.contains(50))
print("Товар з ID 100:", catalog.contains(100))

# 4. Перевіряємо пошук неіснуючого товару
print("\n=== ПОШУК НЕІСНУЮЧОГО ТОВАРУ ===")

product = catalog.find_product(100)

if product:
    print(product)
else:
    print("Товар не знайдено")

# 5. Виводимо весь каталог
print("\n=== ВСІ ТОВАРИ В КАТАЛОЗІ ===")

catalog.show_catalog()

# 6. Перевіряємо додавання товару з повторним ID
print("\n=== ПЕРЕВІРКА ДУБЛЮВАННЯ ID ===")

result = catalog.add_product(Product(50, "Tablet", 20000, 2))

if result:
    print("Товар успішно додано")
else:
    print("Товар з таким ID вже існує") 





# 1. Підрахунок кількості товарів
print("\n=== КІЛЬКІСТЬ ТОВАРІВ ===")

total = catalog.count_products()
print(f"Усього товарів у каталозі: {total}")


# 2. Оновлення кількості товару
print("\n=== ОНОВЛЕННЯ КІЛЬКОСТІ ===")

result = catalog.update_quantity(50, 15)

if result:
    print("Операція успішна")


# 3. Оновлення ціни товару
print("\n=== ОНОВЛЕННЯ ЦІНИ ===")

result = catalog.update_price(50, 35000.50)

if result:
    print("Операція успішна")


# 4. Перевіряємо оновлений товар
print("\n=== ОНОВЛЕНИЙ ТОВАР ===")

product = catalog.find_product(50)

if product:
    print(product)       