import random
computer = random.choice([-1,0,1])
you_input = (input("Enter your choice: "))
you_dict = {"rock": 0, "paper": 1, "scissor": -1}
you = you_dict[you_input]

reverse_dict = {0: "rock", 1: "paper", -1: "scissor"}
print(f"Computer chose: {reverse_dict[computer]}")

if computer == you:
    print("It's a tie!")

else:
    if (computer == 0 and you == -1) or (computer == 1 and you == 0) or (computer == -1 and you == 1):
        print("You lose!")
    else:
        print("You win!")