import random as rng
import os
shellsRng = 0
shellsInMag = []
shellsLive = 0
shellsBlank = 0
shellsInChamber = 0
playerLives = 0
bossLives = 0
turn = "player"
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
  global turn
  if target == "player":
    if shooter == "player": 
      print("You bring the python to your mouth...")
    if shooter == "boss":
      print("The boss aims at you...")
    if shellsInChamber == 0:
      print(f"You live. You have {playerLives} lives remaining.")
      shellsInMag.remove(0)
      if shooter == "player":
        turn = "player"
      if not shellsInMag:
        return
      shellsInChamber = rng.choice(shellsInMag)
    elif shellsInChamber == 1:
      playerLives -= 1
      print(f"BANG! You got shot. You have {playerLives} lives remaining.")
      shellsInMag.remove(1)
      if shooter == "player":
        turn = "boss"
      if not shellsInMag:
        return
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
      if shooter == "boss":
        turn = "boss"
      if not shellsInMag:
        return
      shellsInChamber = rng.choice(shellsInMag)
    elif shellsInChamber == 1:
      bossLives -= 1
      print(f"BANG! The boss got shot. The boss has {bossLives} lives remaining.")
      shellsInMag.remove(1)
      if shooter == "boss":
        turn = "player"
      if not shellsInMag:
        return
      shellsInChamber = rng.choice(shellsInMag)
      if bossLives == 0:
        print("The boss has died.")
        exit()
def round():
  os.system("clear")
  global playerLives
  global bossLives
  global shellsLive
  global shellsBlank
  global turn
  playerLives = 3
  bossLives = 3
  shellsLiveNoun = "shells"
  shellsBlankNoun = "shells"
  shellsLoad()
  if shellsLive == 1:
    shellsLiveNoun = "shell"
  else: 
    shellsLiveNoun = "shells"
  if shellsBlank == 1:
    shellsBlankNoun = "shell"
  else:
    shellsBlankNoun = "shells"
  print(f"{shellsLive} live {shellsLiveNoun}, and {shellsBlank} blank {shellsBlankNoun}.")
  print(shellsInMag)
  print()
  while True:  
    if turn == "player":
      playerChoice = input("Who do you want to shoot? Myself/Boss > ").lower().strip()[0]
      if playerChoice == "m": 
        shoot("player", "player")
      elif playerChoice == "b":
        shoot("boss", "player")
        turn = "boss"
      if not shellsInMag:
        input("No shells left.")
        break
    if turn == "boss":
      if len(shellsInMag) == 1:
        if shellsInChamber == 1:
          bossChoice = 1
        elif shellsInChamber == 0:
          bossChoice = 0
      else: 
        bossChoice = rng.randint(0,1)
      if bossChoice == 0:
        shoot("boss", "boss")
      if bossChoice == 1:
        shoot("player", "boss")
      if not shellsInMag:
        break
while True:
  round()