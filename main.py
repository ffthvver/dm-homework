import math

def read_alphabet():
    while True:
        alphabet = input("Введите алфавит: ").strip()

        if len(alphabet) == 0:
            print("Ошибка: алфавит пустой.")
        elif len(set(alphabet)) != len(alphabet):
            print("Ошибка: символы не должны повторяться.")
        elif any(symbol.isspace() for symbol in alphabet):
            print("Ошибка: нельзя использовать пробелы.")
        else:
            return "".join(sorted(alphabet))

# перевод слова в номер перестановки
def word_to_number(alphabet, word):
    letters = sorted(alphabet)
    number = 1
    n = len(alphabet)

    for i in range(n):
        count = 0

        for letter in letters:
            if letter < word[i]:
                count += 1

        number += count * math.factorial(n - i - 1)
        letters.remove(word[i])

    return number

# перевод номера в перестановку
def number_to_word(alphabet, number):
    letters = sorted(alphabet)
    word = ""
    number = number - 1
    n = len(alphabet)

    for i in range(n):
        f = math.factorial(n - i - 1)
        index = number // f
        number = number % f

        word += letters[index]
        letters.pop(index)

    return word

def main():
    print("Перестановки")
    print("Программа: слово и номер перестановки")
    print("Нумерация начинается с 1")
    print()
    alphabet = read_alphabet()
    n = len(alphabet)
    total = math.factorial(n)
    print("Алфавит: " + alphabet)
    print("Символов: " + str(n) + ", всего перестановок: " + str(total))
    print()

    # часть 1 слово в номер
    print("Часть 1: слово -> номер")
    while True:
        word = input("Введите слово (перестановку алфавита): ").strip()

        if len(word) != n:
            print("Ошибка: длина слова должна быть " + str(n) + ".")
            continue

        if sorted(word) != sorted(alphabet):
            print("Ошибка: '" + word + "' не является перестановкой алфавита.")
            print("Нужны ровно символы: " + str(sorted(alphabet)))
            continue
        print("Номер перестановки: " + str(word_to_number(alphabet, word)))
        break
    print()

    #часть 2 номер в слово
    print("Часть 2: номер -> слово")
    while True:
        text = input("Введите номер (от 1 до " + str(total) + "): ").strip()

        if not text.isdecimal():
            print("Ошибка: нужно ввести целое положительное число.")
            continue

        number = int(text)

        if number < 1 or number > total:
            print("Ошибка: номер должен быть от 1 до " + str(total) + ".")
            continue

        print("Перестановка: " + number_to_word(alphabet, number))
        break

    print()
    print("Готово")

if __name__ == "__main__":
        main()
    