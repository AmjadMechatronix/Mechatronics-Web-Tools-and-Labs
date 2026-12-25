import random 
n =random.randrange(1,200) 
guess =int(input("Enter any number: ")) 
while n!= guess: 
    if guess < n: 12
print("Too low") 
guess = int(input("Enter number again:")) 
# pyrefly: ignore [parse-error]
elif guess > n:
print("Too high!") 
guess = int(input("Enter number again:"))
# pyrefly: ignore [parse-error]
else:
# pyrefly: ignore [invalid-syntax]
break 
print("you guessed it right!!")