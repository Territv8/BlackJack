import random

suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
valueKey = {"A":11, "2":2, "3":3, "4":4, "5":5, "6":6, "7":7, "8":8, "9":9, "10":10, "Jack":10, "Queen":10, "King":10}

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        self.value = valueKey[rank]
        self.name = f'{self.rank} of {self.suit}'

class Deck:
    def __init__(self):
        self.deck = []
        for i in suits:
            for ii in ranks:
                card = Card(i, ii)
                self.deck.append(card)

    def printall(self):
        for i in self.deck:
            print(i.name)

    def draw(self, amount):
        drawn = []
        for i in range(amount):
            draw = random.choice(self.deck)
            drawn.append(draw)
            self.deck.remove(draw)
        return drawn

def handValue(hand):
    ace = 0
    total = 0
    for card in hand:
        total += card.value
        if card.value == 11:
            ace += 1
    while (total > 21) and ace >= 1:
        total -= 10
        ace -= 1
    return total 

def showHands(playerHand, dealerHand, shown=None):
    print("\nDealer's hand: ")
    if shown != None:
        print(shown.name)
        print('unknown')
    else: 
        for i in dealerHand:
            print(i.name)
    print("\nYour hand: ")
    for i in playerHand:
        print(i.name)

def resultCheck(playerHand, dealerHand):
    player = handValue(playerHand)
    dealer = handValue(dealerHand)

    if dealer > 21:
        return True
    elif player == dealer:
        return 'Tie'
    elif player > dealer:
        return True
    elif player < dealer:
        return False

def main():
    deck = Deck()

    dealerHand = deck.draw(2)
    playerHand = deck.draw(2)
    shown = random.choice(dealerHand)

    showHands(playerHand, dealerHand, shown)

    while True:
        action = input("[Hit] or [Stand] : ").strip().title()
        if action == "Hit":
            playerHand.extend(deck.draw(1))
            showHands(playerHand, dealerHand, shown)
            if handValue(playerHand) > 21:
                showHands(playerHand, dealerHand)
                return False
        else:
            break

    while handValue(dealerHand) <=16:
        dealerHand.extend(deck.draw(1))
    showHands(playerHand, dealerHand)

    return resultCheck(playerHand, dealerHand)

playerWins = 0
dealerWins = 0

while True:
    result = main()
    if result:
        print('You Won!')
        playerWins +=1
    elif result == 'Tie':
        print('Tie')
    else:
        print('You Lost!')
        dealerWins += 1

    print('\nDealerWins:', dealerWins)
    print('Player Wins:', playerWins)

    again = input('\nAgain? ').title()
    if again != 'Yes':
        break