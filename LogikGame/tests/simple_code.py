import random

def generate_code():
    numbers = list(range(1, 9))
    #random.sample generuje RŮZNÁ čísla
    return random.sample(numbers, 5) 

def evaluate_input(code, guess):
    black = 0
    white = 0
    
    for i in range(len(guess)):
        if guess[i] == code[i]: #správné číslo (barva) na správném místě -> černý kolíček
            black += 1
        elif guess[i] in code: #správné číslo (barva) na špatném místě -> bílý kolíček
            white += 1
            
    return black, white

def get_input():
    while True:
        data = input("Zadej 5 unikátních čísel od 1 do 8 (oddělených mezerou): ")
        try:
            guess = [int(x) for x in data.split()]
            # Kontrola pravidel
            if len(guess) != 5:
                print("Musíš zadat přesně 5 čísel!")
                continue
            if any(x < 1 or x > 8 for x in guess):
                print("Čísla musí být v rozsahu 1 až 8.")
                continue
            if len(set(guess)) != 5:
                print("Čísla se nesmí opakovat!")
                continue
            return guess
        except ValueError:
            print("Zadávej pouze čísla!")


secret_code = generate_code()

print(f"DEBUG: {secret_code}")
black = 0

while black < 5:
    guess = get_input()

    black, white = evaluate_input(secret_code, guess)
    print(f"Správná barva na správné pozici: {black}")
    print(f"Správná barva na špatné pozici: {white}")

print("vyhrál jsi!")