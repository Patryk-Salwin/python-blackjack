import random

def calculate_points(list_of_cards):
    points = 0
    for card in list_of_cards:
        points += card
    if 11 in list_of_cards and points > 21:
        list_of_cards[list_of_cards.index(11)] = 1
        points -= 10
    return points

def random_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return random.choice(cards)

def computer_won():
    print(f"Your cards: {your_cards} \n Your points: {your_points} \n\n Computer cards: {computer_cards}\n Computer points: {computer_points} \n\n Computer WINS!!!!!")

def user_won():
    print(f"Your cards: {your_cards} \n Your points: {your_points} \n\n Computer cards: {computer_cards}\n Computer points: {computer_points} \n\n USER WIN!!!!!")


while True:
    play_blackjack = input("Do you want to play blackjack? Type 'y' for yes or 'n' for no: \n")
    if play_blackjack == 'n':
        break
    your_points = 0
    computer_points = 0
    more_cards = ""
    your_cards = [random_card(), random_card()]
    computer_cards = [random_card()]
    your_points = calculate_points(your_cards)
    computer_points = calculate_points(computer_cards)
    print(
        f"Your cards: {your_cards} \n Your points: {your_points} \n\n Computer cards: {computer_cards}\n Computer points: {computer_points}\n\n")

    while your_points < 22:
        more_cards = input("Do you want to get next card? Type 'y' for yes or 'n' for no:\n").lower()
        if more_cards == 'n':
            break
        print("\n" * 100)
        if more_cards == 'y':
            your_cards.append(random_card())
            your_points = calculate_points(your_cards)
            print(f"Your cards: {your_cards} \n Your points: {your_points} \n\n Computer cards: {computer_cards}\n Computer points: {computer_points} \n\n")

    while computer_points < 17:
        computer_cards.append(random_card())
        computer_points = calculate_points(computer_cards)

    if computer_points > 21:
        user_won()
    elif your_points > 21:
        computer_won()
    elif computer_points > your_points:
        computer_won()
    elif your_points > computer_points:
        user_won()
    elif your_points == computer_points:
        print("It is a draw !!")

    print("\n" * 100)





