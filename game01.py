import random

rock= '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissor = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''



choices = ["r","p","s"]

computer_choice = random.choice(choices)
# print(computer_choice)

user_choice = input()
print(f"Your Choice:{user_choice}")
if user_choice=="r":
    print(rock)
elif user_choice=="p":
    print(paper)
elif user_choice=="s":
    print(scissor)
else: 
    print("invalid input")

# game rule



print(f"computer_choice:{computer_choice}")

if computer_choice=="r":
    print(rock)
elif computer_choice=="p":
    print(paper)
elif computer_choice=="s":
    print(scissor)

if user_choice=="r" and computer_choice=="s":
    print("Win")
elif user_choice=="r" and computer_choice=="p":
    print("Loose")
elif user_choice=="r" and computer_choice=="r":
    print("Draw")
elif user_choice=="p" and computer_choice=="r":
    print("Win")
elif user_choice=="p" and computer_choice=="s":
    print("Loose")
elif user_choice=="p" and computer_choice=="p":
    print("Draw")
elif user_choice=="s" and computer_choice=="p":
    print("Win")
elif user_choice=="s" and computer_choice=="r":
    print("Loose")
elif user_choice=="s" and computer_choice=="s":
    print("Draw")
