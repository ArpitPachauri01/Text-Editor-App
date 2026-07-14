import random

number_to_guess = random.randint(1,10)
while True:
  try:
    guess = int(input("Guess the number bw 1 and 10: "))

    if guess < number_to_guess:
        print(" too low")
    elif guess > number_to_guess:
        print("too high!")
    else:
        print("congrats! it's correct")
        break
  except ValueError:
    print("please enter a valid number ")
