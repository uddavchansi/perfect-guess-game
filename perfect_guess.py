from random import randint



def easy():
    guess = 1
    n = randint(1,10)
    while True:
        try:
            you = int(input("Guess The Number From 1 To 10:"))

        except ValueError:
            print("Thats Not A Number!!")
            continue
        if you > 10 or you<=0:
            print("Please Enter A Number In The Range Of 1-10")
            continue
        if you == n:
            break   
        elif you>n:
            print("your number is greater")
         
        elif you<n:
            print("your number is smaller")
     
        guess += 1

    print(f"You Win!!\n No Of Guesses = {guess}")


def medium():
    guess = 1
    n = randint(1,100)
    while True:
        try:
            you = int(input("Guess The Number From 1 To 100:"))

        except ValueError:
            print("Thats Not A Number!!")
            continue
        if you > 100 or you<=0 :
            print("Please Enter A Number In The Range Of 1-100")
            continue
        if you == n:
            break   
        elif you>n:
            print("your number is greater")
         
        elif you<n:
            print("your number is smaller")
     
        guess += 1

    print(f"You Win!!\n No Of Guesses = {guess}")

def hard():
    guess = 1
    n = randint(1,1000)
    while True:
        try:
            you = int(input("Guess The Number From 1 To 1000:"))

        except ValueError:
            print("Thats Not A Number!!")
            continue
        if you > 1000 or you<=0:
            print("Please Enter A Number In The Range Of 1-1000")
            continue
        if you == n:
            break   
        elif you>n:
            print("your number is greater")
         
        elif you<n:
            print("your number is smaller")
     
        guess += 1

    print(f"You Win!!\n No Of Guesses = {guess}")

RULES = """
==============================
   GUESS THE NUMBER - RULES
==============================

1. The computer picks a secret number:
   EASY   -> 1 to 10
   MEDIUM -> 1 to 100
   HARD   -> 1 to 1000

2. Type your guess and press enter.

3. After each wrong guess, you get a hint:
   - "your number is greater" -> guess lower
   - "your number is smaller" -> guess higher

4. Only whole numbers inside the range are allowed.
   Letters or numbers outside the range don't
   count as a guess, so you can try again.

5. Keep guessing until you find the number.

6. When you win, the game shows how many guesses
   you took. Fewer guesses = better score!

Good luck!
=============================="""

while True:
    print("""
CHOOSE THE DIFFICULTY (enter 1/2/3)
1.EASY
2.MEDIUM
3.HARD
(press enter to see how to play)""")
    diff = input("> ")

    if diff == "1":
        easy()
        break
    elif diff == "2":
        medium()
        break
    elif diff == "3":
        hard()
        break
    elif diff == "":
        print(RULES)
    else:
        print("INVALID OPTION!!")