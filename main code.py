import random, copy

esc = True #condition to check if player wants to leave
lost = False
letter = [] #stores all letters in a word
Cguess = [] #correct guesses
Wguess = [] #wrong guesses
curLet = [] #current letters
lostP = 0

'''
what the numbers in the list means

0 = ' ' , 1 = '_' , 2 = '|' , 3 = '', 4 = 'O' , 5 = '/', 6 = '\\'

'''

hangman = [ [3],
            [1,1,1,1,1,1,1,0,3],
            [2,0,0,0,0,0,2,0,3],
            [2,0,0,0,0,0,0,0,3],
            [2,0,0,0,0,0,0,0,3],
            [2,0,0,0,0,0,0,0,3],
            [2,1,1,1,0,0,0,0,3],
            [3] ] #Matrix to render the stand and noose

hangCopy = copy.deepcopy(hangman) #Making a deepcopy of the original matrix so when changed, the original list doesn't

#resets the copied hangman matrix
def reMatrix():
    hangCopy[3][6] = 0
    hangCopy[4][6] = 0
    hangCopy[4][5] = 0
    hangCopy[4][7] = 0
    hangCopy[5][5] = 0
    hangCopy[5][7] = 0

    return hangCopy

#Chooses random selected word in a list
def wordChosen():

    with open("Hang man\dictionary of words.txt", "r") as file:
        wordDict = file.read().replace(" ", "").split(",")

    #wordDict = ["time", "person", "year", "way", "day", "thing", "man", "world","life",
                #"hand","part","child","eye","woman","place","work","week","case","point",
                #"government","company","number","group","problem","fact"]
    
    sizeOfDict = len(wordDict) - 1
    
    index = random.randint(0, sizeOfDict) #randomly generates a number for list index
    
    random.shuffle(wordDict) #shuffles the list to increase randomness

    chosen = wordDict[index] #selects the random word from the list

    return chosen

#creates the lists needed
def listGen():

    for n in word:
        letter.append(n)
        curLet.append("_")

#Generates the UI
def hangManUI(normal, lose):
    if normal == 1 and lose == 0:
        for o in hangman:
            for i in o:
                if i == 1:
                    print("_", end='')
                elif i == 2:
                    print("|", end='')
                elif i == 3:
                    print("")
                elif i == 0:
                    print(' ', end='')
        for i in curLet:
            print(i, end=" ")
    elif lose == 1 and normal == 0:
        drawHang(lostP)
        for o in hangCopy:
            for i in o:
                if i == 1:
                    print("_", end='')
                elif i == 2:
                    print("|", end='')
                elif i == 3:
                    print("")
                elif i == 4:
                    print("O", end='')
                elif i == 5:
                    print("/", end='')
                elif i == 6:
                    print("\\", end='')
                elif i == 0:
                    print(' ', end='')
        for i in curLet:
            print(i, end=" ")
    else:
        print("error in hangManUI")

#Renders the stickman on noose if guessed wrongly
def drawHang(lose):
    match lose:
        case 1:
            hangCopy[3][6] = 4
        case 2:
            hangCopy[4][6] = 2 
        case 3:
            hangCopy[4][5] = 5
        case 4:
            hangCopy[4][7] = 6
        case 5:
            hangCopy[5][5] = 5
        case 6:
            hangCopy[5][7] = 6
    return hangCopy

#resets the game
def restart():
    letter.clear()
    Cguess.clear()
    Wguess.clear()
    curLet.clear()

#Calls the word generator and stores it into the variable
word = wordChosen()

#called to reset C and W guess
listGen()

#main part of the game
while esc:
    val = True
    inptCheck = 0 #checks if more than 1 letter is inputted

    if lost == False:
        hangManUI(1,0)

    UInput = str(input("\n\nYour guess: ")).lower()

    for u in UInput:
        inptCheck += 1
    
    if inptCheck > 1:
        print("You've written more than 1 letter, please enter 1 letter.")
        lost = True
        hangManUI(0,1)
    else:
        if UInput in letter:
            Cguess.append(UInput)
            indx = 0
            for x in letter:
                if x != UInput:
                    indx += 1
                if x == UInput:
                    curLet[indx] = UInput
                    indx += 1
            lost = True
            hangManUI(0,1)
        elif UInput not in letter:
            if UInput not in Wguess:
                Wguess.append(UInput)
                lostP += 1
                lost = True
                hangManUI(0,1)
            elif UInput in Wguess:
                print("You've already tried that.")
                lost = True
                hangManUI(0,1)
    
    #Winning condition
    if sorted(Cguess) == sorted(set(letter)):
        print('\nyou won!')
        while val:
            again = str(input("Do you want to play again? (Y/N): ")).upper()
            if again == 'N':
                print("Bruh")
                esc = False
                val = False
            elif again == 'Y':
                word = wordChosen()
                restart()
                listGen()
                reMatrix()
                lostP = 0
                lost = False
                val = False
            else:
                print("please press Y or N, it's not that hard bro.")
                val = True
    #Losing condition
    elif len(Wguess) == 6:
        print('\n\nyou lost!')
        print("your word was:",word)
        while val:
            again = str(input("Do you want to play again? (Y/N): ")).upper()
            if again == 'N':
                print("Bruh")
                esc = False
                val = False
            elif again == 'Y':
                word = wordChosen()
                restart()
                listGen()
                reMatrix()
                lostP = 0
                lost = False
                val = False
            else:
                print("please press Y or N, it's not that hard bro.")
                val = True