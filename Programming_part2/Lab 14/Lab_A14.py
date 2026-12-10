class Node:
    def __init__(self, key, word):  # конструктор для створення нового вузла дерева
        self.key = key              # числовий ключ, який визначає позицію слова
        self.word = word            # інформаційне поле для збереження самого слова
        self.left = None            # вказівник на лівого нащадка (початково порожній)
        self.right = None           # вказівник на правого нащадка (початково порожній)

def insert(root, key, word):          # рекурсивна функція вставки вузла в дерево
    if root is None:                  # якщо досягли порожнього вказівника (NIL)
        return Node(key, word)        # створюємо та повертаємо новий вузол
    if key < root.key:                # якщо новий ключ менший за ключ поточного вузла
        root.left = insert(root.left, key, word)   # йдемо та вставляємо у ліве піддерево
    else:                             # якщо новий ключ більший або рівний
        root.right = insert(root.right, key, word) # йдемо та вставляємо у праве піддерево
    return root                       # повертаємо оновлений корінь піддерева

def print_tree(root):                 # функція симетричного обходу (ліво-корінь-право)
    if root is not None:              # якщо поточний вузол існує (не NIL)
        print_tree(root.left)         # спочатку обходимо ліве піддерево
        print(root.word, end=" ")     # виводимо слово поточного вузла через пробіл
        print_tree(root.right)        # потім обходимо праве піддерево

root = None                           # ініціалізація кореня дерева порожнім вказівником (NIL)

with open("E:\\Codding\\University-Labs\\Programming_part2\\Lab 14\\Text.txt", "r", encoding="utf-8") as file:
    words = file.read().split()       # зчитування тексту з файлу та розбиття на список слів

for i, word in enumerate(words, 1):   # перебір слів із порядковим номером, починаючи з 1
    root = insert(root, i * 10, word) # вставка слова в дерево з ключем 10, 20, 30, 40

print("проміжний результат: ", end="")
print_tree(root)                      # симетричний обхід і виведення початкового речення

root = insert(root, 35, "одним")      # вставка нового вузла з ключем 35 між 30 і 40

print("\nостаточний результат:", end=" ")
print_tree(root)                      # повторний обхід і виведення оновленого речення