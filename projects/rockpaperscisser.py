# Rock Paper Scissers

'''
   Rock Wins against scisser
   scisser wins against paper
   paper wins against rock

   0 = Rock
   1 = paper
   2 = scissers

   | User Choice  | Computer Choice | Result        |
| ------------ | --------------- | ------------- |
| 0 (Rock)     | 0 (Rock)        | Draw          |
| 0 (Rock)     | 1 (Paper)       | Computer Wins |
| 0 (Rock)     | 2 (Scissors)    | User Wins     |
| 1 (Paper)    | 0 (Rock)        | User Wins     |
| 1 (Paper)    | 1 (Paper)       | Draw          |
| 1 (Paper)    | 2 (Scissors)    | Computer Wins |
| 2 (Scissors) | 0 (Rock)        | Computer Wins |
| 2 (Scissors) | 1 (Paper)       | User Wins     |
| 2 (Scissors) | 2 (Scissors)    | Draw          |


   '''

import random

rock = '''
    _______
---'   ____)
      (____)
      (____)
      (___)
---.(___)
'''

paper = '''
    ______
---'   ___)_____
          ______)
          _______)
         _______)
---.___________)
'''

scissors = '''
    ______
---'   ___)_____
          ______)
       __________)
      (___)
---.(____)
'''


game_images = [rock,paper,scissors]
user_chioce = int(input("Enter your chioce (Rock(0),Paper(1),Scissers(2)):"))
if user_chioce >= 3 or user_chioce < 0:
    print("You enter invalid chioce! \n You Loss. ")
else:
    print(game_images[user_chioce])

    computer_chioce = random.randint(0,2)
    print("computer chioce:",game_images[computer_chioce])

    if user_chioce == computer_chioce:
        print("It's Draw")

    elif user_chioce == 2 and computer_chioce == 0:
        print("computer win \n You loss! \n try again")

    elif user_chioce == 0 and computer_chioce == 2:
        print("you Win.")

    elif computer_chioce > user_chioce:
        print("computer win \n You loss! \n try again")
        
    elif user_chioce > computer_chioce:
        print("You win.")
