import random
# it a model which generate random integer number
def game(computer, user):
    if user == computer:
        return 0
    if computer == 1 and user == 0:
        return -1
    if computer == 1 and user == 2:
        return -1
    if computer == 0 and user == 1:
        return -1
    return 1

user = int(input("enter number for snake for 0, for water 1, gun is 2\n"))
computer= random.randint(0,2)
def check(user):
    # for i in range(4):
    if user >= 3:
        print("invalid input")
        exit(0)

        # user = int(input("enter number for snake for 0, for water 1, gun is 2\n"))

temp = check(user)
if temp == 0:
    print("Attempt are over")
    exit(0)

print(user)
print(computer)

score = game(computer, user)

if score == 0:
    print("Its draw")
elif score == -1:
    print("computer won")
else:
    print("You won")

