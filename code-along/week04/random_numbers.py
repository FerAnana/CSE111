import random

def main():
    numbers = [16.2, 75.1, 52.3]
    words = ["many", "rock", "awesome"]
    print(numbers)
    append_random_numbers(numbers)
    print(numbers)
    append_random_numbers(numbers, 4)
    print(numbers)

    append_random_words(words)
    print(words)
    append_random_words(words)
    print(words)
    append_random_words(words, 3)
    print(words)


def append_random_numbers(number_list, quantity=1):
    for _ in range(quantity):
        num = round(random.uniform(0,100), 1)
        number_list.append(num)


def append_random_words(word_list, quantity=1):
    random_word = ["clock", "watch", "phone", "movie", "pedestrian", "mountain"]
    for _ in range(quantity):
        word = random.choice(random_word)
        word_list.append(word)

if __name__ == "__main__":
    main()