# BlackJack
Simple game of BlackJack  
I recreated my first python project, with which I learned object-oriented-programming, with much clearer and more concise code.

It is a simple game of blackjack that gives cards to both the dealer and the player
and allows the player to decide if they want to keep their hand or if they want to draw
another card with the purpose of getting as high a number as possible without getting over 21.

The program starts off by naming the suits and the rank. Then, it creates a card object which has a suit and a rank. A deck is made with a double for-loop that has a card for each rank and suit combination. A method is made allowing you to draw a certaian amount of cards and put it into a new list while removing it from the deck.

The handValue function serves as a way to obtain the value of either the dealer or player's hand while taking into account the nature of the ace which has 2 different values depening on the total value of the hand.

The showHands function is for user convenience- it shows the hands of both the dealer(only 1 card depending on what point of the game) and the player, serving as a good way to keep track for the player.

The resultCheck function calculates the result based on the handvalues.

The main function intializes the start of the game and give the player the ability to hit or stand while also calling the rest of the functions to make the game actually work. Scores are also kept track of to let the player know how many times they won or lost.

Next steps:
-Creating a UI and website
-Adding a betting system to mimic real life
