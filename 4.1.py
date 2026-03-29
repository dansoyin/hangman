import random
from hangman_module import word_list, stages, logo



print(logo)
chose_word =  random.choice(word_list)

placeholder = ""
word_length = len(chose_word)
lives = 6
for potition in range(word_length):
    placeholder += "_"
print("Word to guess:",placeholder)
print(f"**********************{lives}/6 LIVES LEFT**********************")
game_over = False
correct_letter = []

while not game_over:
  guess = input("Guess a letter: ").lower()
  display = ""
  if guess in correct_letter:
      print(f"You've already guessed '{guess}'")
  for i  in chose_word:
      if i == guess:
          display += i
          correct_letter.append(guess)
      elif i in correct_letter:
          display += i
      else:
          display += "_"
  print(display)


  if guess not in chose_word:
      lives -= 1
      print(f"You guessed {guess}, that's not in the word. You lose a life")
      if lives == 0:
        game_over = True
        print(f"**********************IT WAS {chose_word}! YOU LOSE**********************")

  if "_" not in display:
      game_over = True
      print("**********************YOU WIN**********************")
  print(stages[lives]) 
