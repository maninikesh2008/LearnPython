# Slot Machine 

import random
def spin_row():
    symbols = ['🍎', '🍉', '🍒' , '🔔', '⭐️']
    results = []
    # for symbols in range(3):
    #     results.append(random.choice(symbols))
    # return results
    
    # List compreshension
    return [random.choice(symbols) for _ in range(3)]
    #
def print_row(row):
    print(" | ".join(row))
def get_payout(row,bet):
    if row[0]==row[1]==row[2]:
        if row[0] == '🍎':
            return bet * 3
        elif row[1] == '🍉':
            return bet * 3
        elif row[1] == '🍒':
            return bet * 5
        elif row[1] == '🔔':
            return bet * 8
        elif row[1] == '⭐️':
            return bet * 20
    return 0
def main():
    balance = 100

    print("Welcome to Python Slots")
    print("Symbols: 🍎 🍉 🍒 🔔 ⭐️")
    while balance > 0:
        print(f"Current Balance: ${balance}")
        bet = input("Place your bet: ")
        if not bet.isdigit():
            print("Please Enter a vaild number")
            continue
        bet = int(bet)
        if bet > balance:
            print("Insuffecient Funds")
            continue
        if bet <= 0:
            print("Bet must be greater than 0")
        balance -= bet
        row = spin_row()
        print_row(row)
        get_payout(row,bet)
        payout =0
        if payout > 0:
            print(f"you won ${payout}")
        else:
            print("you loose this round")
        balance += payout
        print(balance)

if __name__=="__main__":
    main()