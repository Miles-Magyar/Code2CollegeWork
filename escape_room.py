import random
class puzzle:
  def __init__(self, guess_limit, word_list):
    self.passwords = word_list
    self.guesses_taken = 0
    self.correct = random.choice(passwords)
    for word in passwords:
      if word == correct:
        print(word.capitalize())
      else:
        print(word)
        guess = input("Guess the password: ")
      if guess == correct:
        print("You got it!")
      else:
        guesses_taken+=1
        print("Wrong — try again next time.")
        hint = ("Would you like a hint? - it will subtract from your score! - if so, type \"yes\"")
        if(hint == "yes"):
          print("look at the capitalized word!")
          guesses_taken+=2
class rooms:
  def __init__(self, keylist):
    key = keylist
    password = random.choice(key)
    correct_door = random.choice(["1", "2", "3"])
    print("Welcome to the Escape Room!")
    self.name = input("What's your name? ")
    print(f"Hello, {name}, welcome to the escape room!")
    door = input("What door do you pick? ")
    if(door == correct_door):
      print("You escaped!")
    else:
      print("Locked.")
    guess = input("What's your guess for the password? *not 1, 2, or 3")
    while guess != password:
      guess = input("Incorrect, what's your guess for the password? *not 1, 2, or 3")
    print("Success, you guessed it.")
    
    room = [
      "xxxxxxxx"
      "xx....xx",
      "xex..x.x",
      "xp.x...x",
      "x....xxx",
      "xxxxxxxx"
    ]
    def announce_walls(current_row, current_col):
        if room[current_row - 1][current_col] == "x":
            print("There is a wall above you.")
        if room[current_row + 1][current_col] == "x":
            print("There is a wall below you.")
        if room[current_row][current_col-1] == "x":
            print("There is a wall left of you.")
        if room[current_row][current_col+1] == "x":
            print("There is a wall right of you.")
    player_row = 1
    player_col = 2
    self.steps = 0
    def move(row, col, direction, room):
      new_col = col
      new_row = row
      if(direction.lower()=="up"):
        new_row-=1
      elif(direction.lower()=="down"):
        new_row+=1
      elif(direction.lower()=="left"):
        new_col-=1
      elif(direction.lower()=="right"):
        new_col+=1
      else:
        print("Not a valid command!")
        return new_row, new_col
      if room[new_row][new_col] == 'x':
        print("Hit a wall!")
        return row, col
      elif(room[new_row][new_col] == 'm'):
        solved = mathpuzzle()
        if solved:
          return new_row, new_col
        else:
          print("Did not solve the math puzzle!")
          return row, col
      else:
        return new_row, new_col
    def mathpuzzle():
      solved = false
      eq_list = ["What is the derivative of x? ", "What is the integral of x? (format exponentials as x^n)"]
      eq = random.choice(eq_list)
      answer = "1"
      if(eq == eq_list[1]):
        answer = "x^2"
      for x in range(3):
        if(input(eq) == answer):
          print("Solved!")
          break
        else:
          print("Not quite!")
      return solved
    while room[player_row][player_col] != 'e':
      announce_walls(player_row, player_col)
      steps+=1
      if(room[player_row][player_col] == 'p'):
        p_puzzle = puzzle(3, [
            "fire", 
            "water", 
            "earth", 
            "wind"
        ])
      direction = input("Which way? (up/down/left/right): ")
      player_row, player_col = move(player_row, player_col, direction, room)
      print(f"You are at ({player_row}, {player_col})")
    print("You escaped!")
leaderboard = []
user_list = []
wanna_play = True
while(wanna_play == True):
  print(leaderboard)
  for x in range(4):
    user_list.append(input(f"Add a word to your password list. {x+1}/4"))
  user_puzzle = rooms(user_list)
  leaderboard.append("Name: "+user_puzzle.name+"Guesses on puzzle: "+str(user_puzzle.p_puzzle.guesses_taken)+" Steps taken: "+str(user_puzzle.steps))
  if(input("Do you want to play again? (y/n): ")=="n"):
    wanna_play = False
