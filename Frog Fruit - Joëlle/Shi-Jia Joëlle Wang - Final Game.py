# Shi-Jia Joëlle Wang
# Final Assignment - Making A Game
# 4/28/25 started - 6/10/25 finished

# Importing important things for the game
import random
import pygame
pygame.init()
from pygame import mixer
mixer.init() # this should be for the sound

# Importing images
rawUpArrowPicture = pygame.image.load("up_arrow.png")
upArrowPicture = pygame.transform.scale(rawUpArrowPicture, (100,100)) # Making the images bigger

rawDownArrowPicture = pygame.image.load("down_arrow.png")
downArrowPicture = pygame.transform.scale(rawDownArrowPicture, (100,100))

rawLeftArrowPicture = pygame.image.load("left_arrow.png")
leftArrowPicture = pygame.transform.scale(rawLeftArrowPicture, (100,100))

rawRightArrowPicture = pygame.image.load("right_arrow.png")
rightArrowPicture = pygame.transform.scale(rawRightArrowPicture, (100,100))

backButtonRaw = pygame.image.load("Back_Button.png") # back button
backButtonImage = pygame.transform.scale(backButtonRaw, (50,50)) # re-scale

instructionsScreenShotRaw = pygame.image.load("instruction_for_game.png") # a screen shot from the game for instructions
instructionsScreenShot = pygame.transform.scale(instructionsScreenShotRaw, (380,250)) # change the size

leaf1 = pygame.image.load("leaf_1.png") # :D You found this message how impressive
leaf2 = pygame.image.load("leaf_2.png")
leafGold = pygame.image.load("golden_leaf.png") # only for when the player has a score higher than 1000

    # Images for the game
frogFImageBig = pygame.image.load("Frog_Back.png") #big image of frog
frogF = pygame.transform.scale(frogFImageBig, (100,100)) # scale to small

frogLImageBig = pygame.image.load("Frog_Left.png") #big image of frog left
frogL = pygame.transform.scale(frogLImageBig, (100,100)) # scale to small

frogRImageBig = pygame.image.load("Frog_Right.png") #big image of frog
frogR = pygame.transform.scale(frogRImageBig, (100,100)) # scale to small

frogBImageBig = pygame.image.load("Frog_Front.png") #big image of frog
frogB = pygame.transform.scale(frogBImageBig, (100,100)) # scale to small

appleFruit = pygame.image.load("Red_Apple_Fruit.png") # Red apple
appleEmpty = pygame.image.load("Apple_Unknown.png") # apple unknown
bananaFruit = pygame.image.load("Banana_Fruit.png") # Banana Yellow
bananaEmpty = pygame.image.load("Banana_Unknown.png") # banana unknown
#cherryFruit = pygame.image.load("Cherry_Fruit.png") # cherry too similar to red apple
cherryFruit = pygame.image.load("Cherry_Yellow.png") # Cherry yellow
cherryEmpty = pygame.image.load("Cherry_Unknown.png") # cherry unknown

redHeart = pygame.image.load("Red_Heart.png") # Life heart
grayHeart = pygame.image.load("Gray_Heart.png") # No life heart

rawUpperGrass = pygame.image.load("new_top_grass.png")
rawLowerGrass = pygame.image.load("bottom_grass_new.png")
upperGrass = pygame.transform.scale(rawUpperGrass, (800,100))
lowerGrass = pygame.transform.scale(rawLowerGrass, (800,100))
nightUpperGrass = pygame.image.load("night_upper_grass.png")
nightLowerGrass = pygame.image.load("night_lower_grass.png")

# Game obstacles

# Logs no longer needed, decided frog can go in water instead
#logS = pygame.image.load("Log_Start.png") # Log head
#logE = pygame.image.load("Log_End.png") # Log tail
#logM = pygame.image.load("Log_Middle.png") # Log

turtle_P = pygame.image.load("Purple_Turtle.png") # Purple turtle
turtle_B = pygame.image.load("Blue_Turtle.png") # Blue turtle
turtle_R = pygame.image.load("Pink_Turtle.png") # Pink turtle, called rose to not be the same as Purple with a P
turtle_O = pygame.image.load("Orange_Turtle.png") # Orange turtle
monsterYay = pygame.image.load("Water_Monster.png") # Water monster but not threatening

flipTurtleO = pygame.transform.flip(turtle_O, 1, 0) # flip for better visual
flipTurtleP = pygame.transform.flip(turtle_P, 1, 0)
flipMonster = pygame.transform.flip(monsterYay, 1, 0)
flipTurtleR = pygame.transform.flip(turtle_R, 1, 0)
flipTurtleB = pygame.transform.flip(turtle_B, 1, 0)

currentTurtleO = flipTurtleO # current turtle flipped direction
currentTurtleP = flipTurtleP
currentMonster = flipMonster
currentTurtleR = flipTurtleR
currentTurtleB = flipTurtleB

# Music and imported audio (no copyright, found online)
mixer.music.set_volume(0.7)
gameMusic = mixer.music.load("frog_day_music.wav") # made this music doesn't work :<
ribbit = mixer.Sound("frog_ribbit_key.mp3") # ribbit sound
deadSound = mixer.Sound("pop_death.mp3")
splashSound = mixer.Sound("water_splash.mp3")

# Set up clock for better experience
myClock = pygame.time.Clock()

# Setting up colours
RED = (255,0,0)
ORANGE = (255,128,0)
YELLOW = (255,255,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
PURPLE = (127,0,255)
BLACK = (0,0,0)
WHITE = (255,255,255)
GRAY = (221,234,246)
greenGrass = (5,153,1)
blueBackground = (51,153,255)
# Screen setup
SIZE = (1000,700)
screen = pygame.display.set_mode(SIZE)

# Set up text
pygame.font.init()
menuFont = pygame.font.SysFont("Comic Sans",100)
smallText = pygame.font.SysFont("Comic Sans",30)
bigText = pygame.font.SysFont("Comic Sans",75)

# Setup each screen mode
game = 0
gameLevel2 = 0
menuScreen = 1
gameOverScreen = 0
gameOverScreen2 = 0
heart = 5 # Start with 5 hearts
score = 0
playButtonHover = WHITE # default button colour
commandButtonHover = WHITE # normal button colour
instructionButtonHover = WHITE # default button colour
backButtonHover = WHITE # default back button hover colour
gameOver1Hover = WHITE
gameOver2Hover = WHITE

playRect = pygame.Rect(400,250,200,75)
commandRect = pygame.Rect(400, 400, 200, 75)
instructionRect = pygame.Rect(400, 550, 200, 75)
backRect = pygame.Rect(125,25,50,50)
gameOverButton1Rect = pygame.Rect(385, 350, 200, 100)
gameOverButton2Rect = pygame.Rect(385, 500, 200, 100)

playClick = False
commandClick = False
instructionClick = False

# Set up position
frogX = 500
frogY = 600

menuApplex = random.randint(100, 800)  # random position
menuAppley = random.randint(100, 300)
menuBananax = random.randint(100, 800)
menuBananay = random.randint(100, 300)
menuCherryx = random.randint(100, 800)
menuCherryy = random.randint(100, 300)

# Set up game settings
fruitList = ["apple","banana","cherry","apple","banana","cherry","apple","banana","cherry"] # all fruits (each appear 3 times so if lucky you can get all three the same fruit
gameFruitList = [] # empty list, 3 chosen fruit

fruit1 = 0
fruit2 = 0
fruit3 = 0

fruitTook1 = 0
fruitTook2 = 0
fruitTook3 = 0

fruitCarry = "Empty" # track current fruit carrying
fruitCollected = [0,0,0] # default is all false, track which fruit collected
frogFace = "Back" # frog facing position
leafx1 = random.randint(50, 850) # Doesn't work when they were in the same line
leafx2 = random.randint(50, 850)
leafx3 = random.randint(50, 850)
leafx4 = random.randint(50, 850)

# Obstacles
turtleOX = 200  # default positions
turtleOY = 100
turtlePX = 300
turtlePY = 200
monsterX = 100
monsterY = 300
turtleRX = 400
turtleRY = 400
turtleBX = 600
turtleBY = 500
turtleODirection = 1
turtlePDirection = 1
monsterDirection = 1  # 1 for right, -1 for left
turtleRDirection = 1
turtleBDirection = 1

frogRect = pygame.Rect(frogX, frogY, 100, 100)
turtleORect = pygame.Rect(turtleOX,turtleOY,100,100)
turtlePRect = pygame.Rect(turtlePX,turtlePY,100,100)
monsterRect = pygame.Rect(monsterX, monsterY, 100, 100)
turtleRRect = pygame.Rect(turtleRX,turtleRY,100,100)
turtleBRect = pygame.Rect(turtleBX,turtleBY,100,100)

# background background to fit in a screen of 1000 by 700
def background(screen):
    pygame.draw.rect(screen,(153,204,255),(0,0,100,700)) # I seperated them into 2 collums so when it draws it does not glitch as much
    screen.blit(frogR,(0,00))
    screen.blit(frogR,(0,200))
    screen.blit(frogR,(0,400))
    screen.blit(frogR,(0,600))

    pygame.draw.rect(screen,(153,204,255),(900,0,100,700))
    screen.blit(frogL, (900, 0))
    screen.blit(frogL, (900, 200))
    screen.blit(frogL, (900, 400))
    screen.blit(frogL, (900, 600))
background(screen)

# Background when the game starts
def gameBackground(screen,gameFruitList):
    pygame.draw.rect(screen, (153, 204, 255),(0, 0, 100, 700)) # Display hearts
    for deadHeart in range(1,6): # make all dead heart hiding under
        screen.blit(grayHeart, (0,deadHeart*100))
    if game == 1 or gameLevel2 == 1: # so that when they lose there won't be an extra heart
        for lifeHeart in range(1,heart+1): # cover up the dead heart with how many are left
            screen.blit(redHeart, (0,lifeHeart*100))
    if game == 0 and gameOverScreen == 1 or gameLevel2 == 0 and gameOverScreen2 == 1: # if the game ends and player still has heart(S)
        if heart != 0:
            for leftOverHeart in range(1, heart+1):
                screen.blit(redHeart, (0,leftOverHeart*100))
    pygame.draw.rect(screen, (153, 204, 255), (900, 0, 100, 700)) # Display fruits

    for i in range(0, 3):
        if fruitTook1 == 1 and i == 0:  # First fruit took
            if gameFruitList[i] == "apple":
                screen.blit(appleFruit, (900, i*2*100+100))
            elif gameFruitList[i] == "banana":
                screen.blit(bananaFruit, (900, i*2*100+100))
            elif gameFruitList[i] == "cherry":
                screen.blit(cherryFruit, (897, i*2*100+100))
        elif fruitTook2 == 1 and i == 1:
            if gameFruitList[i] == "apple":
                screen.blit(appleFruit, (900, i * 2 * 100 + 100))
            elif gameFruitList[i] == "banana":
                screen.blit(bananaFruit, (900, i * 2 * 100 + 100))
            elif gameFruitList[i] == "cherry":
                screen.blit(cherryFruit, (897, i * 2 * 100 + 100))
        elif fruitTook3 == 1 and i == 2:  # Third fruit delivered
            if gameFruitList[i] == "apple":
                screen.blit(appleFruit, (900, i * 2 * 100 + 100))
            elif gameFruitList[i] == "banana":
                screen.blit(bananaFruit, (900, i * 2 * 100 + 100))
            elif gameFruitList[i] == "cherry":
                screen.blit(cherryFruit, (897, i * 2 * 100 + 100))
        else:
            if gameFruitList[i] == "apple": # display empty fruits
                screen.blit(appleEmpty,(900,i*2*100+100))
            elif gameFruitList[i] == "banana":
                screen.blit(bananaEmpty,(900,i*2*100+100))
            elif gameFruitList[i] == "cherry":
                screen.blit(cherryEmpty,(897,i*2*100+100))

# back button function
def backButton(screen):
    pygame.draw.rect(screen, backButtonHover,(125,25,50,50)) # Back button to menu
    screen.blit(backButtonImage,(125,25)) # back button visual

# background graphics for menu
def mainMenu(screen):
    pygame.draw.rect(screen, blueBackground,(100,0,800,700))
    screen.blit(appleFruit, (menuApplex,menuAppley)) # random positions for these fruits
    screen.blit(bananaFruit, (menuBananax,menuBananay))
    screen.blit(cherryFruit, (menuCherryx,menuCherryy))
    screen.blit(appleFruit, (menuApplex+687, menuAppley+300))
    screen.blit(cherryFruit, (menuCherryx-220,menuCherryy+259))
    screen.blit(bananaFruit, (menuBananax-300,menuBananay+240))

    gameMenuTextBlack = menuFont.render("F r o g  F r u i t", 1, BLACK) # the shadow of the text
    gameMenuTextWhite = menuFont.render("F r o g  F r u i t", 1, WHITE)
    screen.blit(gameMenuTextBlack, (125, 15))
    screen.blit(gameMenuTextWhite, (135, 20))

    pygame.draw.rect(screen, playButtonHover,(400,250,200,75)) # Play Button
    playTextButton = smallText.render("PLAY", 1, BLUE)
    screen.blit(playTextButton, (465, 265))

    pygame.draw.rect(screen, commandButtonHover,(400,400,200,75)) # Commands Button
    commandTextButton = smallText.render("Commands", 1, BLUE)
    screen.blit(commandTextButton, (430, 415))

    pygame.draw.rect(screen, instructionButtonHover,(400,550,200,75)) # How to play button (if lock this and only unlock when they win would be too evil)
    instructionTextButton = smallText.render("How To Play", 1, BLUE)
    screen.blit(instructionTextButton, (415, 565))
    background(screen)
mainMenu(screen)

# Game screen background, removed level of difficulty
def gameScreenBackground(screen):
    if game == 1:
        pygame.draw.rect(screen, blueBackground,(100,0,800,700)) # Water
        screen.blit(upperGrass,(100,0))
        screen.blit(lowerGrass,(100,600))

    if gameLevel2 == 1:
        pygame.draw.rect(screen, (49,140,232), (100, 0, 800, 700))  # Water Night
        screen.blit(nightUpperGrass, (100, 0))
        screen.blit(nightLowerGrass, (100, 600))

# Game fruits system
def gameFruitScreen(screen,gameFruitList):
    for i in range(0,3): # draw un-collected fruit
        if fruitCollected[i] != 1: # Filters out empty :>
            if gameFruitList[i] == "apple":
                screen.blit(appleFruit, (i*2*100+200,0))
            elif gameFruitList[i] == "banana":
                screen.blit(bananaFruit, (i*2*100+200,0))
            elif gameFruitList[i] == "cherry":
                screen.blit(cherryFruit, (i*2*100+200,0))

# Game screen
def gameScreen(screen):
    gameScreenBackground(screen)
    gameFruitScreen(screen,gameFruitList)
    if fruitCarry != "Empty" and frogY != 600: # if the player is carrying a fruit
        fruitOnFrog = smallText.render("Carrying "+fruitCarry, 1, BLUE)
        screen.blit(fruitOnFrog, (390, 650))

# Game Over screen
def gameOver(screen,score):
    pygame.draw.rect(screen,blueBackground,(100,0,800,700))
    screen.blit(leaf1, (leafx1,0))  # skip a line for each leaf
    if score >= 1000: # golden leaf if the score is above or equal to 1000
        screen.blit(leafGold, (leafx2,200))
    if score < 1000:
        screen.blit(leaf2, (leafx2,200))
    screen.blit(leaf1, (leafx3,400))
    screen.blit(leaf2, (leafx4,600))
    gameOverText = bigText.render("Game Over", 1, WHITE) # Telling player that their time has come, game over
    screen.blit(gameOverText, (300, 5))
    if fruitCollected != [1,1,1]:
        gameOverLose = smallText.render("You lost! Try again?", 1, WHITE) # letting person know they lost
        screen.blit(gameOverLose, (350, 120))
    if fruitCollected == [1,1,1] and gameOverScreen == 1:  # if collected all fruits but first level
        gameOverWin1 = smallText.render("Careful, turtles are more active at night...", 1, WHITE)  # letting person know they lost
        screen.blit(gameOverWin1, (200, 120))
    if fruitCollected == [1,1,1] and gameOverScreen2 == 1: # if collected all fruits or more
        gameOverWin = smallText.render("You won! Play again?", 1, WHITE) # letting person know they lost
        screen.blit(gameOverWin, (350, 120))

    finalScoreText = bigText.render("Score: %i"%score, 1, WHITE) # display the score
    screen.blit(finalScoreText, (300, 175))

    if gameOverScreen == 1 and fruitCollected == [1,1,1]: # if they pass the level
        pygame.draw.rect(screen, gameOver1Hover, (385, 350, 200, 100)) # Play again button
        gameOverReplayText = smallText.render("Next Level", 1, BLUE)
        screen.blit(gameOverReplayText, (410, 375))

    if gameOverScreen == 1 and fruitCollected != [1,1,1] or gameOverScreen2 == 1 and fruitCollected != [1,1,1]: # if they lost
        pygame.draw.rect(screen, gameOver1Hover, (385, 350, 200, 100))  # Play again button
        gameOverReplayText = smallText.render("Try Again", 1, BLUE)
        screen.blit(gameOverReplayText, (415, 375))

    if gameOverScreen2 == 1 and fruitCollected == [1,1,1]: # if they won both levels
        pygame.draw.rect(screen, gameOver1Hover, (385, 350, 200, 100))  # Play again button
        gameOverReplayText = smallText.render("Play Again", 1, BLUE)
        screen.blit(gameOverReplayText, (415, 375))

    pygame.draw.rect(screen, gameOver2Hover, (385, 500, 200, 100)) # Give up button, returns to menu
    gameOverGiveUpText = smallText.render("Menu", 1, BLUE)
    screen.blit(gameOverGiveUpText, (445, 525))

# Frog facing direction
def frogFacing(screen, frogFace):
    if frogFace == "Front":
        screen.blit(frogF, (frogX, frogY))
    if frogFace == "Right":
        screen.blit(frogR, (frogX, frogY))
    if frogFace == "Left":
        screen.blit(frogL, (frogX, frogY))
    if frogFace == "Back": # only going back to bottom row
        screen.blit(frogB, (frogX, frogY))

# Blit enemies
def drawEnemies(screen):
    screen.blit(currentTurtleO, (turtleOX, turtleOY))
    screen.blit(currentTurtleP, (turtlePX, turtlePY))
    screen.blit(currentMonster, (monsterX, monsterY))
    screen.blit(currentTurtleR, (turtleRX, turtleRY))
    screen.blit(currentTurtleB, (turtleBX, turtleBY))

# Did the enemies flip?
def flipReset(turtleODirection,turtlePDirection,monsterDirection,turtleRDirection,turtleBDirection): # first function without screen?
    if turtleODirection != 1: # if facing left
        pygame.transform.flip(turtle_O, 1, 0) # flip to match original, visual
    if turtlePDirection != 1:
        pygame.transform.flip(turtle_P, 1, 0)
    if monsterDirection != 1:
        pygame.transform.flip(monsterYay, 1, 0)
    if turtleRDirection != 1:
        pygame.transform.flip(turtle_R, 1, 0)
    if turtleBDirection != 1:
        pygame.transform.flip(turtle_B, 1, 0)

# Command list screen
def commandScreen(screen):
    pygame.draw.rect(screen, blueBackground,(100,0,800,700)) # Background
    commandScreenText = bigText.render("Command Keys", 1, WHITE)
    screen.blit(commandScreenText, (250, 5))

    screen.blit(upArrowPicture, (150, 125))
    commandScreenText = smallText.render("Click on UP key to move up.", 1, WHITE)
    screen.blit(commandScreenText, (300, 150))

    screen.blit(leftArrowPicture, (150, 275))
    commandScreenText = smallText.render("Click on LEFT key to move left.", 1, WHITE)
    screen.blit(commandScreenText, (300, 300))

    screen.blit(rightArrowPicture, (150, 425))
    commandScreenText = smallText.render("Click on RIGHT key to move right.", 1, WHITE)
    screen.blit(commandScreenText, (300, 450))

    screen.blit(downArrowPicture, (150, 575))
    commandScreenText = smallText.render("Click on DOWN key to move down.", 1, WHITE)
    screen.blit(commandScreenText, (300, 600))

    backButton(screen)

# Instruction screen
def howToPlayScreen(screen):
    pygame.draw.rect(screen, blueBackground,(100,0,800,700)) # Background
    howToPlayText = bigText.render("How To Play", 1, WHITE)
    screen.blit(howToPlayText, (300, 5))

    howToPlayInstruction = smallText.render("Press the arrow keys to walk up, down, left and right", 1, WHITE)
    screen.blit(howToPlayInstruction, (130, 125))

    screen.blit(upArrowPicture,(150,200)) # up arrow picture
    screen.blit(downArrowPicture,(350,200)) # down arrow
    screen.blit(leftArrowPicture,(550,200)) # left arrow
    screen.blit(rightArrowPicture,(750,200)) # right arrow

    howToPlayGoal1 = smallText.render("Collect all fruits", 1, WHITE) # divided into 2 parts to save space for the image
    screen.blit(howToPlayGoal1, (130, 350))
    howToPlayGoal2 = smallText.render("across the river", 1, WHITE)
    screen.blit(howToPlayGoal2, (130, 395))
    pygame.draw.rect(screen, WHITE, (400,350,400,270)) # Placeholder for the image
    screen.blit(instructionsScreenShot,(410,360)) # screenshot that shows the game's goal
    howToPlayExtra = smallText.render("Note: You can only carry one fruit at once", 1, WHITE) # Extra information
    screen.blit(howToPlayExtra, (200, 625))
    backButton(screen)

while True:
    count = 0
    for event in pygame.event.get():  # Read events IT WORKED!
        if event.type == pygame.QUIT:  # To quit
            pygame.quit()
        elif event.type == pygame.MOUSEBUTTONDOWN: # check for mouse press
            mx, my = event.pos
            playClick = False
            commandClick = False
            instructionClick = False

            # check for any clicks in the menu
            if mx >= 400 and mx <= 600 and my >= 250 and my <= 325 and playClick == False and menuScreen == 1: # if clicked on "play" button
                playClick = True
                commandClick = False
                instructionClick = False
                menuScreen = 0
                game = 1
                score = 0 # reset score, will not change score in game over screen like this
                fruitList = ["apple", "banana", "cherry", "apple", "banana", "cherry", "apple", "banana","cherry"]  # all fruits
                random.shuffle(fruitList)
                gameFruitList = fruitList[:3] # get 3 fruits
                fruitCarry = "Empty"  # no fruit on frog
                fruitCollected = [0, 0, 0]  # reset all 0
                fruit1 = 0  # reset fruit being picked (temporary, will reset fruit if lose heart)
                fruit2 = 0
                fruit3 = 0
                frogFace = "Back"
                frogX = 500
                frogY = 600
                turtleOX = 200  # default positions
                turtleOY = 100
                turtlePX = 300
                turtlePY = 200
                monsterX = 100
                monsterY = 300
                turtleRX = 400
                turtleRY = 400
                turtleBX = 600
                turtleBY = 500
                count = 0
                heart = 5  # Reset to start with 5 hearts
                currentTurtleO = flipTurtleO  # current turtle flipped direction
                currentTurtleP = flipTurtleP
                currentMonster = flipMonster
                currentTurtleR = flipTurtleR
                currentTurtleB = flipTurtleB
                flipReset(turtleODirection, turtlePDirection, monsterDirection, turtleRDirection, turtleBDirection)
                turtleODirection = 1  # reset their direction in code
                turtlePDirection = 1
                monsterDirection = 1
                turtleRDirection = 1
                turtleBDirection = 1
                fruitTook1 = 0
                fruitTook2 = 0
                fruitTook3 = 0
                frogRect = pygame.Rect(frogX, frogY, 100, 100)
                turtleORect = pygame.Rect(turtleOX, turtleOY, 100, 100)  # set rect
                turtlePRect = pygame.Rect(turtlePX, turtlePY, 100, 100)
                monsterRect = pygame.Rect(monsterX, monsterY, 100, 100)
                turtleRRect = pygame.Rect(turtleRX, turtleRY, 100, 100)
                turtleBRect = pygame.Rect(turtleBX, turtleBY, 100, 100)
                gameScreen(screen)
                gameBackground(screen, gameFruitList)
                screen.blit(frogB, (frogX, frogY))
            if mx >= 400 and mx <= 600 and my >= 400 and my <= 475 and game == 0 and menuScreen == 1: # if they clicked on the command button in the menu
                playClick = False
                commandClick = True
                instructionClick = False
                menuScreen = 0
                game = 0
                gameLevel2 = 0
                commandScreen(screen)

            if mx >= 400 and mx <= 600 and my >= 550 and my <= 625 and game == 0 and menuScreen == 1: # if they clicked on the instructions (how to play) button in the menu
                playClick = False
                commandClick = False
                instructionClick = True
                menuScreen = 0
                game = 0
                gameLevel2 = 0
                howToPlayScreen(screen)
            if menuScreen == 0: # if the game has not started and the menu is not open
                if mx >= 125 and mx <= 175 and my >= 25 and my <= 75 and game == 0: # if it clicks on the back button
                    playClick = False
                    commandClick = False
                    instructionClick = False
                    menuScreen = 1
                    menuApplex = random.randint(100,300) # random position for the fruits in the menu
                    menuAppley = random.randint(100,300)
                    menuBananax = random.randint(300, 500)
                    menuBananay = random.randint(100, 300)
                    menuCherryx = random.randint(500, 800)
                    menuCherryy = random.randint(100, 300)
                    mainMenu(screen) # draw menu again
    if commandClick == True:
        mousePosition = pygame.mouse.get_pos()  # get mouse position
        if backRect.collidepoint(mousePosition):  # if the mouse is placed on the play
            backButtonHover = GRAY
        else:
            backButtonHover = WHITE
        commandScreen(screen)
    if instructionClick == True:
        mousePosition = pygame.mouse.get_pos()  # get mouse position
        if backRect.collidepoint(mousePosition):  # if the mouse is placed on the play
            backButtonHover = GRAY
        else:
            backButtonHover = WHITE
        howToPlayScreen(screen)

    if menuScreen == 1: # OUTSIDE the other loop, thank you Mr. K
        mainMenu(screen)
        mousePosition = pygame.mouse.get_pos() # get mouse position
        if playRect.collidepoint(mousePosition): # if the mouse is placed on the play
            playButtonHover = GRAY
        else:
            playButtonHover = WHITE
        if commandRect.collidepoint(mousePosition): # if the mouse hovers on the commds
            commandButtonHover = GRAY
        else:
            commandButtonHover = WHITE
        if instructionRect.collidepoint(mousePosition): # if the mouse hovers on top of the how to play button
            instructionButtonHover = GRAY
        else:
            instructionButtonHover = WHITE

    while game == 1 or gameLevel2 == 1:
        playClick = False
        commandClick = False
        instructionClick = False
        #pygame.mixer.music.play(-1) # -1 for loop I think? # doens't work ! !
        if frogRect.colliderect(turtleORect) or frogRect.colliderect(turtlePRect) or frogRect.colliderect(monsterRect) or frogRect.colliderect(turtleRRect) or frogRect.colliderect(turtleBRect):  # If frog and any enemy collide
            heart -= 1
            frogX = 500
            frogY = 600
            frogRect = pygame.Rect(frogX, frogY, 100, 100) # update position again
            frogFace = "Back"
            splashSound.play()
            deadSound.play()
            if fruitCarry != "Empty": # if the player is carrying a fruit
                if fruit1 == 1: # reset the collected in game list (only the slot the fruit was taken)
                    fruitCollected[0] = 0
                    fruit1 = 0
                    fruitTook1 = 0
                elif fruit2 == 1:
                    fruitCollected[1] = 0
                    fruit2 = 0
                    fruitTook2 = 0
                elif fruit3 == 1:
                    fruitCollected[2] = 0 # IT WORKED
                    fruit3 = 0
                    fruitTook3 = 0
            fruitCarry = "Empty"
            pygame.draw.rect(screen, RED, (100, 0, 800, 700))
            pygame.display.flip()
            pygame.time.wait(75)  # wait a bit, make screen red to warn
            gameScreen(screen)
            frogFacing(screen, frogFace)
            drawEnemies(screen)

        if count == 10:  # Only update every 10 frames to reduce flick screens
            if turtleOX >= 800:  # turtle orange
                turtleODirection = -1
                currentTurtleO = turtle_O
            if turtleOX <= 100:
                turtleODirection = 1
                currentTurtleO = flipTurtleO
            if turtlePX >= 800:  # turtle purple
                turtlePDirection = -1
                currentTurtleP = turtle_P
            if turtlePX <= 100:
                turtlePDirection = 1
                currentTurtleP = flipTurtleP
            if monsterX >= 800:  # change direction
                monsterDirection = -1
                currentMonster = monsterYay
            if monsterX <= 100:
                monsterDirection = 1
                currentMonster = flipMonster
            if turtleRX >= 800:  # turtle red
                turtleRDirection = -1
                currentTurtleR = turtle_R
            if turtleRX <= 100:
                turtleRDirection = 1
                currentTurtleR = flipTurtleR
            if turtleBX >= 800:  # turtle blue
                turtleBDirection = -1
                currentTurtleB = turtle_B
            if turtleBX <= 100:
                turtleBDirection = 1
                currentTurtleB = flipTurtleB
            if game == 1:
                turtleOX += turtleODirection * 50
                turtlePX += turtlePDirection * 100
                monsterX += monsterDirection * 25
                turtleRX += turtleRDirection * 50
                turtleBX += turtleBDirection * 10
            if gameLevel2 == 1: # Level 2 speed
                turtleOX += turtleODirection * 100
                turtlePX += turtlePDirection * 100  # decided to keep it 100
                monsterX += monsterDirection * 35
                turtleRX += turtleRDirection * 100
                turtleBX += turtleBDirection * 50

            gameBackground(screen, gameFruitList)
            gameScreen(screen)
            frogFacing(screen, frogFace)
            drawEnemies(screen)
            count = 0
            turtleORect = pygame.Rect(turtleOX, turtleOY, 100, 100) # update their location
            turtlePRect = pygame.Rect(turtlePX, turtlePY, 100, 100)
            monsterRect = pygame.Rect(monsterX, monsterY, 100, 100)
            turtleRRect = pygame.Rect(turtleRX, turtleRY, 100, 100)
            turtleBRect = pygame.Rect(turtleBX, turtleBY, 100, 100)

        for event in pygame.event.get():  # Read events
            if event.type == pygame.QUIT:  # To quit
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    gameScreen(screen)
                    frogY -= 100
                    if frogY < 0: # does not allow user to go past the screen
                        frogY += 100
                    frogFace = "Front"
                    frogRect = pygame.Rect(frogX, frogY, 100, 100) # update position
                    screen.blit(frogF, (frogX, frogY))
                    drawEnemies(screen)
                    ribbit.play()

                elif event.key == pygame.K_DOWN: # when they press down
                    gameScreen(screen)
                    frogY += 100
                    if frogY > 600: # prevent user to go too low and out below the screen
                        frogY -= 100
                    frogFace = "Back"
                    frogRect = pygame.Rect(frogX, frogY, 100, 100) # update pos
                    screen.blit(frogB, (frogX, frogY))
                    drawEnemies(screen)
                    ribbit.play()

                elif event.key == pygame.K_LEFT:
                    gameScreen(screen)
                    frogX -= 100
                    if frogX < 100: # prevent player to go too left
                        frogX += 100
                    frogFace = "Left"
                    frogRect = pygame.Rect(frogX, frogY, 100, 100) # update frog pos
                    screen.blit(frogL, (frogX, frogY))
                    drawEnemies(screen)

                elif event.key == pygame.K_RIGHT:
                    gameScreen(screen)
                    frogX += 100
                    if frogX > 800: # prevent frog to go too right
                        frogX -= 100
                    frogFace = "Right"
                    frogRect = pygame.Rect(frogX, frogY, 100, 100) # see where frog is
                    screen.blit(frogR, (frogX, frogY))
                    drawEnemies(screen)

                if frogY == 0 and fruitCarry == "Empty":
                    if frogX == 200 and fruitCollected[0] != 1: # if the frog is at the position of the first fruit
                        fruitCarry = gameFruitList[0]
                        fruitCollected[0] = 1 # first slot becomes collected
                        fruit1 = 1 # for saying we are picking this fruit, in case of drop can see which one it is
                        gameScreen(screen) # redraw top row, makes fruit gone
                        frogFacing(screen, frogFace) # makes frog face where it last press after redrawing the game screen
                    if frogX == 400 and fruitCollected[1] != 1: # if the frog is at the position of the second fruit
                        fruitCarry = gameFruitList[1]
                        fruitCollected[1] = 1 # second slot becomes collected
                        fruit2 = 1
                        gameScreen(screen) # redraw top row, makes fruit go blink gone
                        frogFacing(screen, frogFace)
                    if frogX == 600 and fruitCollected[2] != 1: # if the frog is at the position of the third fruit
                        fruitCarry = gameFruitList[2]
                        fruitCollected[2] = 1 # 3rd slot becomes collected
                        fruit3 = 1
                        gameScreen(screen) # redraw top row, makes fruit gone
                        frogFacing(screen, frogFace)
                        drawEnemies(screen)
                    myClock.tick(80)

                if frogY == 600 and fruitCarry != "Empty": # if the frog has fruit and is at the original side of the river
                    if fruit1 == 1:
                        fruitTook1 = 1
                    elif fruit2 == 1:
                        fruitTook2 = 1
                    elif fruit3 == 1:
                        fruitTook3 = 1
                    gameScreen(screen)
                    drawEnemies(screen)
                    frogFacing(screen, frogFace)
                    pygame.display.flip()
                    score += 150 # 300 score when they get the fruit
                    fruitCarry = "Empty"  # Reset carrying fruit into empty
                    fruit1 = 0 # reset all
                    fruit2 = 0
                    fruit3 = 0

                    if fruitCollected == [1,1,1]:
                        score += 50 # if all 3 slots is collected, make score 1000 (333x3 becomes 999 and this is the last score) no not anymore
                        score += heart*100 # maximum score of 1000
                        gameBackground(screen, gameFruitList)
                        pygame.display.flip()
                        pygame.time.wait(3000) # 3 seconds for the player to celebrate
                        leafx1 = random.randint(50, 850)
                        leafx2 = random.randint(50, 850)
                        leafx3 = random.randint(50, 850)
                        leafx4 = random.randint(50, 850)
                        if game == 1:
                            game = 0
                            gameOverScreen = 1
                        if gameLevel2 == 1:
                            gameLevel2 = 0
                            gameOverScreen2 = 1
                        break

        # below only for grids, will remove later.
        #pygame.draw.line(screen, BLACK,(100,0),(100,700))
        #pygame.draw.line(screen, BLACK,(200,0),(200,700))
        #pygame.draw.line(screen, BLACK,(300,0),(300,700))
        #pygame.draw.line(screen, BLACK,(400,0),(400,700))
        #pygame.draw.line(screen, BLACK,(500,0),(500,700))
        #pygame.draw.line(screen, BLACK,(600,0),(600,700))
        #pygame.draw.line(screen, BLACK,(700,0),(700,700))
        #pygame.draw.line(screen, BLACK,(800,0),(800,700))
        #pygame.draw.line(screen, BLACK,(900,0),(900,700))

        # horizontal
        #pygame.draw.line(screen, BLACK,(100,0),(900,0))
        #pygame.draw.line(screen, BLACK,(100,100),(900,100))
        #pygame.draw.line(screen, BLACK,(100,200),(900,200))
        #pygame.draw.line(screen, BLACK,(100,300),(900,300))
        #pygame.draw.line(screen, BLACK,(100,400),(900,400))
        #pygame.draw.line(screen, BLACK,(100,500),(900,500))
        #pygame.draw.line(screen, BLACK,(100,600),(900,600))
        #pygame.draw.line(screen, BLACK,(100,700),(900,700))
        pygame.display.flip()
        count += 1 # for frames
        myClock.tick(80) # Wait for enough 100 fps, prevents slow

        if heart == 0:
            gameBackground(screen, gameFruitList)
            screen.blit(grayHeart, (0, 100))
            pygame.display.flip()
            pygame.time.wait(3000) # 3 seconds to let the player reflect on their mistakes
            leafx1 = random.randint(50, 850)
            leafx2 = random.randint(50, 850)
            leafx3 = random.randint(50, 850)
            leafx4 = random.randint(50, 850)
            if game == 1:
                game = 0
                gameOverScreen = 1
            if gameLevel2 == 1:
                gameLevel2 = 0
                gameOverScreen2 = 1

    for event in pygame.event.get():  # Read events IT WORKED!
        if event.type == pygame.QUIT:  # To quit
            pygame.quit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos
    if game == 0 and gameLevel2 == 0:
        if gameOverScreen == 1 or gameOverScreen2 == 1:
            gameOver(screen,score)
            gameBackground(screen, gameFruitList)
            for event in pygame.event.get():  # Read events
                if event.type == pygame.QUIT:  # To quit
                    pygame.quit()
                if event.type == pygame.MOUSEBUTTONDOWN:  # check for mouse press
                    mx, my = event.pos
                    if mx >= 385 and mx <= 585 and my >= 350 and my <= 450: # Play again button
                        fruitTook1 = 0 # reset this no matter what
                        fruitTook2 = 0
                        fruitTook3 = 0
                        turtleODirection = 1  # reset their direction in code
                        turtlePDirection = 1
                        monsterDirection = 1
                        turtleRDirection = 1
                        turtleBDirection = 1
                        frogX = 400
                        frogY = 600
                        heart = 5  # Reset to start with 5 hearts
                        currentTurtleO = flipTurtleO  # current turtle flipped direction
                        currentTurtleP = flipTurtleP
                        currentMonster = flipMonster
                        currentTurtleR = flipTurtleR
                        currentTurtleB = flipTurtleB
                        flipReset(turtleODirection, turtlePDirection, monsterDirection, turtleRDirection,turtleBDirection)
                        fruitCarry = "Empty"  # empty the track current fruit
                        fruit1 = 0  # reset fruit being picked (temporary, will reset fruit if lose heart)
                        fruit2 = 0
                        fruit3 = 0
                        turtleOX = 200  # default positions
                        turtleOY = 100
                        turtlePX = 300
                        turtlePY = 200
                        monsterX = 100
                        monsterY = 300
                        turtleRX = 400
                        turtleRY = 400
                        turtleBX = 600
                        turtleBY = 500
                        count = 0
                        frogRect = pygame.Rect(frogX, frogY, 100, 100)
                        turtleORect = pygame.Rect(turtleOX, turtleOY, 100, 100)  # set rect
                        turtlePRect = pygame.Rect(turtlePX, turtlePY, 100, 100)
                        monsterRect = pygame.Rect(monsterX, monsterY, 100, 100)
                        turtleRRect = pygame.Rect(turtleRX, turtleRY, 100, 100)
                        turtleBRect = pygame.Rect(turtleBX, turtleBY, 100, 100)
                        if fruitCollected == [1,1,1]: # if they won
                            fruitList = ["apple", "banana", "cherry", "apple", "banana", "cherry", "apple", "banana","cherry"]  # all fruits
                            random.shuffle(fruitList)
                            gameFruitList = fruitList[:3]  # get 3 fruits
                            if gameOverScreen == 1:
                                game = 0
                                gameLevel2 = 1
                            if gameOverScreen2 == 1:
                                score = 0 # reset score for if level 2 is done
                                game = 1
                                gameLevel2 = 0
                            gameOverScreen2 = 0
                            gameOverScreen = 0
                            fruitCollected = [0, 0, 0]  # reset to all false
                            gameScreen(screen)
                            screen.blit(frogB, (frogX, frogY))

                        elif fruitCollected != [1,1,1]: # if they lost
                            fruitList = ["apple", "banana", "cherry", "apple", "banana", "cherry", "apple", "banana","cherry"]  # all fruits
                            random.shuffle(fruitList)
                            gameFruitList = fruitList[:3]  # get 3 fruits
                            gameLevel2 = 0
                            game = 1
                            score = 0 # reset score
                            gameOverScreen2 = 0
                            gameOverScreen = 0
                            fruitCollected = [0,0,0]  # reset all to none
                            gameScreen(screen)
                            screen.blit(frogB, (frogX, frogY))
                    if mx >= 385 and mx <= 585 and my >= 500 and my <= 600: # Return to menu button
                        if gameOverScreen == 1:
                            game = 0
                            gameOverScreen = 0
                        if gameOverScreen2 == 1:
                            gameLevel2 = 0
                            gameOverScreen2 = 0
                        menuScreen = 1
                        background(screen)
                        mainMenu(screen)
        mousePosition = pygame.mouse.get_pos()  # get mouse position
        if gameOverButton1Rect.collidepoint(mousePosition):
            gameOver1Hover = GRAY
        else:
            gameOver1Hover = WHITE
        if gameOverButton2Rect.collidepoint(mousePosition):
            gameOver2Hover = GRAY
        else:
            gameOver2Hover = WHITE

    pygame.display.flip()
    myClock.tick(80)  # 80 fps
