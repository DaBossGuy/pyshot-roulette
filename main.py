import random as rng
import inflect
shellsRng = int
shellsInMag = []
shellsLive = int
shellsBlank = int
shellsInChamber = int
playerLives = int
bossLives = int
def singular(word):
  inflect.engine().singular_noun(word)
  return word
def plural(word):
  inflect.engine().plural_noun(word)
  return word
def shellsLoad(shellsMin = 3, shellsMax = 8):
  shellsMin -= 2
  shellsMax -= 2
  global shellsInMag
  global shellsBlank
  global shellsLive
  global shellsInChamber
  shellsRng = rng.randint(shellsMin,shellsMax)
  for i in range(shellsRng):
    shellsInMag.append(rng.randint(0,1))
  shellsInMag.append(1)
  shellsInMag.append(0)
  shellsLive = shellsInMag.count(1)
  shellsBlank = shellsInMag.count(0)
  shellsInChamber = rng.choice(shellsInMag)
def shoot(target = None, shooter = None):
  global playerLives
  global bossLives
  global shellsInChamber
  global shellsInMag
  if target == "player":
    if shooter == "player": 
      print("You bring the python to your mouth...")
    if shooter == "boss":
      print("The boss aims at you...")
    if shellsInChamber == 0:
      print(f"You live. You have {playerLives} lives remaining.")
      shellsInMag.remove(0)
      shellsInChamber = rng.choice(shellsInMag)
    elif shellsInChamber == 1:
      playerLives -= 1
      print(f"BANG! You got shot. You have {playerLives} lives remaining.")
      shellsInMag.remove(1)
      shellsInChamber = rng.choice(shellsInMag)
      if playerLives == 0:
        print("You have died.")
        exit()
  if target == "boss":
    if shooter == "player": 
      print("You aim at the boss...")
    if shooter == "boss":
      print("The boss aims at the python at himself...")
    if shellsInChamber == 0:
      print(f"The boss lives. The boss has {bossLives} lives remaining.")
      shellsInMag.remove(0)
      shellsInChamber = rng.choice(shellsInMag)
    elif shellsInChamber == 1:
      bossLives -= 1
      print(f"BANG! The boss got shot. The boss has {bossLives} lives remaining.")
      shellsInMag.remove(1)
      shellsInChamber = rng.choice(shellsInMag)
      if bossLives == 0:
        print("The boss has died.")
        exit()
def round():
  global playerLives
  global bossLives
  global shellsLive
  global shellsBlank
  playerLives = 3
  bossLives = 3
  shellsLiveNoun = "shells"
  shellsBlankNoun = "shells"
  shellsLoad()
  if shellsLive == 1:
    shellsLiveNoun = singular(shellsLiveNoun)
  else: 
    shellsLiveNoun = plural(shellsLiveNoun)
  if shellsBlank == 1:
    shellsBlankNoun = singular(shellsLiveNoun)
  else:
    shellsBlankNoun = plural(shellsBlankNoun)
  print(f"There are {shellsLive} live {shellsLiveNoun}, and {shellsBlank} blank {shellsBlankNoun}.")
  print(shellsInMag)
  print(singular(shellsBlankNoun))
  while True:  
    playerChoice = input("Who do you want to shoot? Myself/Boss > ").lower().strip()[0]
    if playerChoice == "m": 
      shoot("player", "player")
    elif playerChoice == "b":
      shoot("boss", "player")
    bossChoice = rng.randint(0,1)
    if bossChoice == 0:
      shoot("boss", "boss")
    if bossChoice == 1:
      shoot("player", "boss")
round()