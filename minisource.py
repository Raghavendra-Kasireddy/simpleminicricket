import random
Toss=int(input("System: choose Even(0) or Odd(1)"))
Even,Odd,batting,bowling=0,1,3,5
bottoss=random.randrange(1,7)
playertoss=int(input("You: "))
print("Bot: ",bottoss)
Tossresult=playertoss+bottoss
print("Toss_result :",Tossresult)
#game functions
innings=1
def Batting():
    global fpbatscore,innings
    pscore,pstat,out=0,9,10
    while pstat is not out :
        phit=int(input("You : "))
        bball=random.randrange(1,7)
        print("Bot : ",bball) 
        if phit != bball :
            pscore+=phit
            print("your score is ",pscore)
            fpbatscore=pscore
            if innings==2 and pscore<=(fbbatscore+1):
                print("Target",fbbatscore+1,"::::::::::::::::::Total chase left for you to win :::::::::::",fbbatscore+1-pscore)
            elif innings==2 and pscore>=fbbatscore+1:
                print("()()()()()()()()()() You win ()(()()()()()()()()()")
                pstat+=1 
            elif innings==2 and pscore==fbbatscore:
                print("...........Its a draw match....................\n.............want a rematch ?............") 
        elif phit==bball:
            pstat+=1
            print()
            print("___________OUT__________\nyour final score is ",fpbatscore)
            innings=2
        
            

def Bowling():
    global fbbatscore,innings
    bscore,bstat,out=0,9,10
    while bstat is not out :
        pball=int(input("You : "))
        bhit=random.randrange(1,7)
        print("Bot : ",bhit)
        
        if pball != bhit :
            bscore+=bhit
            print("Bot's score is ",bscore)
            fbbatscore=bscore
            if innings==2 and bscore<=(fpbatscore+1):
                print("Target ",fpbatscore+1,"::::::::::::Total chase left for Bot to win ::::::;",fpbatscore+1-bscore)
            elif innings==2 and bscore>=(fpbatscore+1):
                print("()()()()()()()()()() BOT won ()(()()()()()()()()()")
                bstat+=1 
            elif innings==2 and bscore==fpbatscore:
                print("...........Its a draw match....................\n.............want a rematch ?............") 
        elif bhit==pball :
            bstat+=1
            print("___________OUT__________")
            
            print("Bot's final score is ",fbbatscore)
            innings=2
        

# game logic
if Tossresult%2 is Even :
    print("_______the Toss is Even______-")
    if Toss is Even :
        choice_p=int(input("choose batting(3) or bowling(5)"))
        if choice_p is batting :
            print("------------------first innings--------------")
            Batting()
            print("innings",innings)
            print("------------------second innings--------------")
            Bowling()
            if fpbatscore>fbbatscore:
                print('..........You won the match by ',fpbatscore-fbbatscore,'runs.............')
            elif fpbatscore<fbbatscore:
                print('..........You lost the match by ',fbbatscore-fpbatscore,'runs............')
            elif fpbatscore==fbbatscore:
                print("...........Its a draw match....................\n.............want a rematch............")
        elif choice_p is bowling :
            print("------------------first innings--------------")
            Bowling()
            print("innings",innings)
            print("------------------second innings--------------")
            Batting()
            if fpbatscore>fbbatscore:
                print('..........You won the match by ',fpbatscore-fbbatscore,'runs.............')
            elif fpbatscore<fbbatscore:
                print('..........You lost the match by ',fbbatscore-fpbatscore,'runs............')

    else :
        choice_b=random.randrange(3,6,2)
        if choice_b is batting:
            print("the bot chose to BAT first\n------------------first innings--------------")
            Bowling()
            print("------------------second innings--------------")
            Batting()
            if fpbatscore>fbbatscore:
                print('..........You won the match by ',fpbatscore-fbbatscore,'runs.............')
            elif fpbatscore<fbbatscore:
                print('..........You lost the match by ',fbbatscore-fpbatscore,'runs............')
        elif choice_b is bowling:
            print("the bot chose to BOWL first\n------------------first innings--------------")
            Batting()
            print("------------------second innings--------------")
            Bowling()
            if fpbatscore>fbbatscore:
                print('..........You won the match by ',fpbatscore-fbbatscore,'runs.............')
            elif fpbatscore<fbbatscore:
                print('..........You lost the match by ',fbbatscore-fpbatscore,'runs............')
else :
    print("_______the Toss is Odd_______-")
    if Toss is Odd :
        choice_p=int(input("choose batting(3) or bowling(5)"))
        if choice_p is batting :
            print("------------------first innings--------------")
            Batting()
            print("------------------second innings--------------")
            Bowling()
            if fpbatscore>fbbatscore:
                print('..........You won the match by ',fpbatscore-fbbatscore,'runs.............')
            elif fpbatscore<fbbatscore:
                print('..........You lost the match by ',fbbatscore-fpbatscore,'runs............')
        elif choice_p is bowling :
            print("------------------first innings--------------")
            Bowling()
            print("------------------second innings--------------")
            Batting()
            if fpbatscore>fbbatscore:
                print('..........You won the match by ',fpbatscore-fbbatscore,'runs.............')
            elif fpbatscore<fbbatscore:
                print('..........You lost the match by ',fbbatscore-fpbatscore,'runs............')

    else :
        choice_b=random.randrange(3,6,2)
        if choice_b is batting:
            print("the bot chose to BAT first\n------------------first innings--------------")
            Bowling()
            print("------------------second innings--------------")
            Batting()
            if fpbatscore>fbbatscore:
                print('..........You won the match by ',fpbatscore-fbbatscore,'runs.............')
            elif fpbatscore<fbbatscore:
                print('..........You lost the match by ',fbbatscore-fpbatscore,'runs............')

        elif choice_b is bowling:
            print("the bot chose to BOWL first\n------------------first innings--------------")
            Batting()
            print("------------------second innings--------------")
            Bowling()
            if fpbatscore>fbbatscore:
                print('..........You won the match by ',fpbatscore-fbbatscore,'runs.............')
            elif fpbatscore<fbbatscore:
                print('..........You lost the match by ',fbbatscore-fpbatscore,'runs............')