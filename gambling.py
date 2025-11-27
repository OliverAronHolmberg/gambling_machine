import random
import time
import os

def randomize():
    symbols = ["⭐", "🍐", "👑"]
    chosen_number = random.randint(0, 2)
    chosen_symbol = symbols[chosen_number]

    return chosen_symbol


print("--- Welcome to gambling machine ---")

while True:
    alt = input("Do you want to gamle? (q to quit): ")

    if alt.lower() == "q":
        break
    else:
        os.system("cls")
        symbol1 = randomize()
        symbol2 = randomize()
        symbol3 = randomize()
        print(f"|x|  |x|  |x|")
        time.sleep(1)
        os.system("cls")
        print(f"|{symbol1}|  |x|  |x|")
        time.sleep(1)
        os.system("cls")
        print(f"|{symbol1}|  |{symbol2}|  |x|")
        time.sleep(1)
        os.system("cls")
        print(f"|{symbol1}|  |{symbol2}|  |{symbol3}|")

        if symbol1 == symbol2 and symbol1 == symbol3:
            print("!!You won!!")
        else:
            print("You lost")
        
        

