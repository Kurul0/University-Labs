class Node: 
    def __init__(self, data):             # конструктор вузла
        self.data = data                  # збереження символу
        self.next = None                  # порожній вказівник
    
class Queue: 
    def __init__(self):                   # конструктор черги
        self.head = None                  # вказівник на початок
        self.tail = None                  # вказівник на кінець

    def is_empty(self):                   # перевірка на порожнечу
        return self.head is None          # повертає істину, якщо порожньо

    def enqueue(self, data):              # додавання в кінець
        new_node = Node(data)             # створення вузла
        
        if self.is_empty():               # якщо черга порожня
            self.head = new_node          # голова вказує на новий вузол
            self.tail = new_node          # хвіст вказує на новий вузол
        else:                             # якщо черга вже має елементи
            self.tail.next = new_node     # старий хвіст вказує на новий вузол
            self.tail = new_node          # пересуваємо хвіст на новий вузол

    def dequeue(self):                    # вилучення з початку
        if self.is_empty():               # захист від порожньої черги
            return None                   # повертаємо порожнечу
        value = self.head.data            # зберігаємо дані з початку
        self.head = self.head.next        # пересуваємо голову далі
        if self.head is None:             # якщо черга спорожніла
            self.tail = None              # зануляємо хвіст
        return value                      # повертаємо збережене значення

q = Queue()                               # створення екземпляра черги

with open("E:\\Codding\\University-Labs\\Programming_part2\\Lab 13\\Text.txt", "r") as file:
    tokens = file.read().split()          # зчитування та розбиття тексту

for item in tokens:                       # перебір кожного символу з файлу
    if item.isdigit():                    # перевірка чи є символ числом
        q.enqueue(int(item))              # додавання числа у чергу
    else:                                 # інакше (це знак)
        q.enqueue(item)                   # додавання знака у чергу

result = q.dequeue()                      # витягуємо перше число як стартову базу

while not q.is_empty():                   # цикл працює, поки черга не спорожніє
    operator = q.dequeue()                # витягуємо знак операції
    next_num = q.dequeue()                # витягуємо друге число для дії

    if operator == '+':                   # якщо дія додавання
        result = result + next_num        # виконуємо додавання
    elif operator == '-':                 # якщо дія віднімання
        result = result - next_num        # виконуємо віднімання
    elif operator == '*':                 # якщо дія множення
        result = result * next_num        # виконуємо множення
    elif operator == '/':                 # якщо дія ділення
        result = result / next_num        # виконуємо ділення

print("результат:", result)               # виведення кінцевого результату