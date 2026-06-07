import random
number=random.randint(1,100)
count =0
print("Number Guessing Game")
while True:
    
    while True:
        try:
            guess=int(input("please guess the number bw 1-100:"))
            break
        except ValueError:
            print("please write a valid type number")
            continue    
    count=count+1
    print(f"Guess:{count}")    
    if number<guess:
        print("your gussed is too high")
    elif number>guess:
        print("your gussed is too low")
    else:
        print(f"Hurrah you won the game in {count} attempts")
        while True:
            char=input("Play Again? (y/n)")
            if char.lower()=="y" or char.lower()=="n":
                break
            else:
                continue
        if char.lower()=='y':
            number=random.randint(1,100)
            count=0
            continue
        else:
            print("Thanks for playing")
            break
        