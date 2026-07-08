import tkinter
import random

screen=tkinter.Tk()
screen.geometry("750x750")
screen.title("RPS.py")
screen.config(bg="white")
global clicked
pick = False
clicked = False
score=0
label_widget=tkinter.Label(screen, text="Rock Paper Scissors", bg="white", fg="black")
label_widget.place(x=325, y=20)

def rockp():
    global clicked
    clicked = True
    pick="rock"
    computer_choice=random.randint(1,3)
    if computer_choice == 1:
        computer_choice="rock"
    if computer_choice == 2:
        computer_choice="paper"
    if computer_choice == 3:
        computer_choice="scissors"
    choice.config(text="User choice: " + pick)
    choice2.config(text="Computer choice: " + computer_choice)
    
def paperp():
    global clicked
    clicked = True
    pick="paper"
    computer_choice=random.randint(1,3)
    if computer_choice == 1:
        computer_choice="rock"
    if computer_choice == 2:
        computer_choice="paper"
    if computer_choice == 3:
        computer_choice="scissors"
    choice.config(text="User choice: " + pick)
    choice2.config(text="Computer choice: " + computer_choice)

def scissorsp():
    global clicked
    clicked = True
    pick="scissors"
    computer_choice=random.randint(1,3)
    if computer_choice == 1:
        computer_choice="rock"
    if computer_choice == 2:
        computer_choice="paper"
    if computer_choice == 3:
        computer_choice="scissors"
    choice.config(text="User choice: " + pick)
    choice2.config(text="Computer choice: " + computer_choice)
    if pick=="scissors" and computer_choice == 3:
        
    if pick=="scissors" and computer_choice == 2:
        score=score+1
        scored.config(text='player score:' + str(score))
    if pick=="scissors" and computer_choice == 1:
        score=score-1
        scored.config(text=str(score))
    if pick=="paper" and computer_choice == 3:
        score=score-1
        scored.config(text=str(score))
    if pick=="paper" and computer_choice == 2:
        scored.config(text=str(score))
    if pick=="paper" and computer_choice == 1:
        score=score+1
        scored.config(text=str(score))
    if pick=="rock" and computer_choice == 3:
        score=score+1
        scored.config(text=str(score))
    if pick=="rock" and computer_choice == 2:
        score=score-1
        scored.config(text=str(score))
    if pick=="rock" and computer_choice ==1:
        scored.config(text=str(score))
scored.config(text='player score:' + str(score))
    



rock=tkinter.Button(screen, text="Rock", bg="red", fg="black", command=rockp)
rock.place(x=297, y=60)

paper=tkinter.Button(screen, text="Paper", bg="blue", fg="black", command=paperp)
paper.place(x=357, y=60)

scissors=tkinter.Button(screen, text="Scissors", bg="green", fg="black", command=scissorsp)
scissors.place(x=417, y=60)

choice=tkinter.Label(screen, text='', bg="white", fg="black")
choice.place(x=332, y=90)



choice2=tkinter.Label(screen, text="", bg="white", fg="black")
choice2.place(x=332, y=120)

scored=tkinter.Label(screen, text=str(score), bg="white", fg="black")
scored.place(x=332, y=150)

compscored=tkinter.Label(screen, text=str(cscore), bg="white", fg="black")
compscored.place(x=332, y=160)
screen.mainloop()