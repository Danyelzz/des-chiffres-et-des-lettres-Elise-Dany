import random

#A1
def generate_target():
    """The function will return a random number betweeen (100,999)"""
    return random.randint(100, 999)

#A2
def generate_numbers():
    """ The function will generate 6 numbers in a list with 1 or 2 big numbers and the rest of the numbers will be small"""
    numbers = []
    bignumber = [25,50,75,100]
    count = (random.randint(1,2))
    while len(numbers) < 6:
        if len(numbers)< count:
            numbers.append(random.choice(bignumber))
        else:
            numbers.append(random.randint(1,10))
    return numbers

#A3
def evaluate (text,numbers):
    """verify the input according to a few conditions"""
    for char in text:
        if char not in "0123456789/+-*() ":
            raise ValueError("at least one characters is not allowed")
    compact = text.replace(" ", "")
    if "**" in compact or "//" in compact or "()" in compact: #avoid cheating by squaring or double division and empty brackets would cause an error
        raise ValueError("this computation is not valid, you are not allowed to do square or double division or and empty brackets")

    # checking that each number used is used only once
    only_numbers= text
    for symbol in "/+-*()":
        only_numbers = only_numbers.replace(symbol, " ")
    available = list(numbers)
    for n in only_numbers.split():
        if int(n) not in available:
            raise ValueError("you cannot use ",n)
        available.remove(int(n))

    try:
        result = eval(text)
    except (SyntaxError, ZeroDivisionError,TypeError):
        raise ValueError(" this computation is not valid ")
    if result <= 0 or result != int(result):
        raise ValueError("the result has to be a positive integer")
    return int( result)


def read_expression(numbers):
    """compute the computation"""
    text = input("Your calculation:").strip()
    if text == "":
            return None
    try:
            return evaluate(text, numbers)
    except ValueError as error:
            print(error)
    return None

#A4
def difference (target, guess):
    """" The function will return the gap between the target and the the player's number that he picked """
    dif = target - guess
    if target > guess:
        dif = target - guess
    else:
        dif = guess - target


    if dif == 0:
        print("Perfect")
    elif dif <= 10:
        print("Close")
    elif dif <= 50:
        print("Ok")
    else:
        print("Very far")
    return dif
    


#A5
def number_score (target, guess):
    """" the function returns the points of the number round, the closer of the number you are, the more points you get"""
    S = 100 - (difference(target,guess))//10
    if S <= 0:
        S = 0
    return (S)


#B1
Vowels ="aeiou"
Consonants = "bcdfghjklmnpqrstxvwyz"
def draw_letters():
    """ Ask the player 10 times to input a vowel (V) or a consonant (C) and return the 10 random letters (the player cannot choose wich consonnant or vowel will get out)"""
    letters = []
    for i in range (10):    
        result = input("Vowel or Consonant ?(V or C): ")
        while result != "V" and result != "C":
            print("Error, you need to type a C for a consonant or a V for a vowel")
            result = input("Vowel or Consonant ?(V or C): ")
        if result == "V":
            letters.append(random.choice(Vowels))
        else:
            letters.append(random.choice(Consonants))
        print("All the letters tested so far:", letters)
    return letters

#B2
def letter_counts (letters):
    """ the function counts how many times we have a lettter and it will return a dictionnary """
    counts = {}
    for letter in letters:
        if letter in counts:
            counts[letter] += 1
        else:
            counts[letter]= 1
    return (counts)
def can_build(word, counts):
    """the function test if we can write a word with our letters, if yes it will return True, if not it will return False"""
    needed = letter_counts(word)
    for letter in word:
        if letter not in counts:
            return False
        elif needed [letter] > counts [letter]:
            return False
    return True

#B3&4

def load_words(path):
    """Read the words file and return the words put in lowercase"""
    words = set()
    file = open(path, encoding="utf-8")
    for line in file:
        words.add(line.strip().lower())
    file.close()
    return words


def ask_word(counts, words):
    """Ask for a word, and return it if it validates the conditions"""
    word = input("Your word: ").strip().lower()
    if word == "":
        return ""
    if not can_build(word, counts):
        print("You cannot build this word with the letters you're given")
    elif word not in words:
        print("This word does not exist...")
    else:
        return word
    return ""


def longest_word(counts, words):
    """Return the longest word that can be built with your letters given"""
    oneofthebest = ""
    for word in words:
        if len(word)> len(oneofthebest) and can_build(word, counts):
            oneofthebest = word
    return oneofthebest

#B5
def letter_score (best, player_word):
    """" The function returns the points for the letter round ! You can loose 10 points for each letter that is less than the best word"""
    l = len(player_word)
    L = len(best)
    if l == 0:
        print("No word input,the best word was", best)
        return 0
    S = 100 - ((L - l)*10)
    if S <= 0:
        S = 0
    elif S > 100:
        S = 100


    if S == 100:
        print("Perfect")
    elif S >= 70:
        print("Good")
    else:
        print("the best word was", best)
    return (S)


#C1
def main():
    """Play one numbers round and one letters round"""
    try:
        words = load_words("words.txt")
    except FileNotFoundError:
        print("words.txt is missing in the folder: look at the README to download it from the link put there")
        return

    print("NUMBERS ROUND:")
    target = generate_target()
    numbers = generate_numbers()
    print("Target:", target)
    print("Numbers:", numbers)
    guess = read_expression(numbers)
    if guess is None:
        print("No answer: 0 points")
        score_numbers = 0
    else:
        print("Your result:", guess)
        score_numbers = number_score(target,guess)
        print("Points:", score_numbers)

    print("LETTERS ROUND:")
    letters = draw_letters()
    counts = letter_counts(letters)
    word = ask_word(counts, words)
    best = longest_word(counts, words)
    score_letters = letter_score(best, word)
    print("Longest word:", best or "none")
    print("Points:", score_letters)
    print("\nTOTAL:", score_numbers + score_letters, "/ 200")


if __name__ == "__main__":
    main()





