import random

money = 10000
inredlist = False
inblacklist = False
inevenlist = False
inoddlist = False

playagain = True

redlist = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
blacklist = [2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33, 35]
oddlist = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35]
evenlist = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36]

print("Welcome to my rollet simulator!\n"
      "In this simulator you start whit 10 000$ and want to earn as much as poseble!\n"
      "\n"
      "You can chose to bet on numbers 0-36, odd or even, black or red\n"
      "The red numbers are 1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36 ant the rest are black exept 0!\n"
      "Even, odd, black and red gives dubble the money back and singel numbers give you 35 times the amount  "
      "\n"
      "Good Luck!")

while playagain:
    print("Lets GO!")

    print ("What do you want to bet on?")

    beton = input(">").upper()

    print("How much do you want to bet?")

    betvalue = int(input(">"))

    if betvalue <= 0:
        raise ValueError("Please enter only positive numbers")

    print("OK lets spin!!!")

    rightGuess = random.randint(0,36)

    if rightGuess in redlist:
        inredlist = True
    elif rightGuess in blacklist:
        inblacklist = True

    if rightGuess in evenlist:
        inevenlist = True
    elif rightGuess in oddlist:
        inoddlist = True
        

    print(f"The ball landed on {rightGuess}")

    if beton == rightGuess:
        money = money + betvalue
        print("WOW you won!")
        print (f"You now have {money}$")
    elif (beton == "RED" and inredlist == True):
        money = money + betvalue
        print("It landed on red you won!\n"
        f"You now have {money}")
    elif (beton == "BLACK" and inblacklist == True):
          money = money + betvalue
          print("It landed on black you won!\n"
          f"You now have {money}")
    elif (beton == "EVEN" and inevenlist == True):
          money = money + betvalue
          print("It landed on even you won!\n"
          f"You now have {money}")
    elif (beton == "ODD" and inevenlist == True):
          money = money + betvalue
          print("It landed on odd you won!\n"
          f"You now have {money}")
    else:
        money = money - betvalue
        print("You lost sory!")
        print(f"You now have {money}$")


    if (money <= 0):
          print("You are out of money. Want to restart?\n"
               "Yes (y) or No (n)")
          restartYN = input(">").upper()
          if (restartYN == "YES" or restartYN == "Y"):
              money = 10000
              playagain = True
              print("OK")
          else:
              playagain = False
              print("OK bye!")

    else:
        print("Want to play again?\n"
              "Yes (y) or No (n)")

        anser = input(">").upper()

        if (anser == "YES" or anser == "Y"):
             playagain = True
        else:
             playagain = False


