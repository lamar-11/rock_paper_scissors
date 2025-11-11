import random
print ("The rule :")
print ("1-rock brak the scissors\n""2-scissors cut the paper\n""3-paper cover the rock")
user=input("Inter you'r choies\n").lower()

computer=random.choice(["rock","paper","scissors"])
print(f"computer choice: {computer}")

if user == computer :
    print("its tie")

elif user == "rock" and computer == "scissors":
    print("you win!!! rock brak the scissors")

elif user == "scissors" and computer == "paper":
    print("you win!!! scissors cut the paper")

elif user == "paper" and computer == "rock" :
    print("you win!!! paper cover the rock")

else:
    print("you lose")