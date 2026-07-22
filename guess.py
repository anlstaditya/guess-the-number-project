#code for game , huessing the number

import random
n = random.randint(1,100) 
a = -1
guesses = 1
while(a != n):
    a = int(input("Guess the number:"))
    if(a>n):
        print("lower the number please")
    elif(a<n):
        print("higher the number please")
        guesses +=1
print(f"You have guessed the number {n} correct in {guesses} attempts")