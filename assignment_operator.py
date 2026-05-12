print("----Game score tracker---")
score=0
bonus=0
score=int(input("enter your score:"))
while True:
    print("menu\n")
    print("1.add points\n")
    print("2.decrease points\n")
    print("3.bonus points\n")
    print("4.display points\n")
    print("5.exit\n")
    choice=int(input("enter your choice:"))
    if choice==1:
        score+=float(input("how many points will get added?:"))
        print("your score is",score)
        break
    elif choice==2:
        score-=float(("how many points will get decreased?:"))
        print("your score is",score)
        break
    elif choice==3:
        bonus=float(input("what is the percentage of bonus?:"))
        score+=score*(bonus/100)
        print("your score is",score)
        break
    elif choice==4:
        print("display points")
        break
    else:
        print("exit\n")
