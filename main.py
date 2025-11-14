from sys import maxsize
from guess_game.GuessGame import GuessGame
from guess_game.utils import getInputList, getIntInput, getRangeInput

while True:
    choice = getInputList(["Start The Game, if you are dare enough"])
    minValue = getIntInput("Min Value")
    maxValue = getIntInput("Max Value") 
    while maxValue == minValue or maxValue <= 0 or minValue <= 0:
        print("Please enter a valid positive intger!")
        minValue = getIntInput("Min Value")
        maxValue = getIntInput("Max Value") 
    if maxValue < minValue:
        maxValue, minValue = minValue, maxValue
    
    maxAttemps = getRangeInput("Max Attemps", 0, maxValue - minValue)
    game = GuessGame(minValue, maxValue, maxAttemps)

    game.generateRandomNumber()

    if choice == 0:
        game.exit()

    print(f"You have max attemps of {game.getMaxAttemps()}\n")
    while True:
        print(game.attemp())

        state = game.getState()
        if state:
            break
        else:
            continue

        
        



