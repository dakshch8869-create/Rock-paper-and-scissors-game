import cv2
import numpy as np
import random

rock = np.zeros((200,200), dtype="uint8")
paper = np.zeros((200,200), dtype="uint8")
scissor = np.zeros((200,200), dtype="uint8")

rock_draw = np.zeros((200,200), dtype="uint8")
paper_draw = np.zeros((200,200), dtype="uint8")
scissor_draw = np.zeros((200,200), dtype="uint8")

pt1 = (126,105)
pt2 = (182,79)

pt3 = (100,79)
pt4 = (185,104)

cv2.circle(rock,(100,100),20,255,2)

cv2.circle(paper,(100,100),60,255,-1)

cv2.putText(paper,"Paper",(60,25),
            cv2.FONT_HERSHEY_SIMPLEX,1,255,1)
cv2.putText(rock,"Rock",(60,25),
            cv2.FONT_HERSHEY_SIMPLEX,1,255,1)
cv2.putText(scissor,"Scissor",(40,25),
            cv2.FONT_HERSHEY_SIMPLEX,0.8,255,1)

cv2.circle(rock_draw,(100,100),20,255,2)

cv2.circle(paper_draw,(100,100),60,255,-1)

cv2.putText(paper_draw,"Paper",(60,25),
            cv2.FONT_HERSHEY_SIMPLEX,1,255,1)
cv2.putText(rock_draw,"Rock",(60,25),
            cv2.FONT_HERSHEY_SIMPLEX,1,255,1)
cv2.putText(scissor_draw,"Scissor",(40,25),
            cv2.FONT_HERSHEY_SIMPLEX,0.8,255,1)

cv2.circle(rock,(75,80),12,255,2)
cv2.circle(rock,(125,80),10,255,2)
cv2.circle(rock,(80,125),10,255,2)
cv2.circle(rock,(120,125),12,255,2)

cv2.circle(rock_draw,(75,80),12,255,2)
cv2.circle(rock_draw,(125,80),10,255,2)
cv2.circle(rock_draw,(80,125),10,255,2)
cv2.circle(rock_draw,(120,125),12,255,2)

cv2.line(paper,(120,90),pt2,255,6)
cv2.line(paper,(100,101),pt4,255,6)
cv2.line(paper,(100,113),(180,120),255,6)
cv2.line(paper,(100,114),(170,50),255,6)
cv2.line(paper,(100,115),(130,25),255,12)

cv2.line(paper_draw,(120,90),pt2,255,6)
cv2.line(paper_draw,(100,101),pt4,255,6)
cv2.line(paper_draw,(100,113),(180,120),255,6)
cv2.line(paper_draw,(100,114),(170,50),255,6)
cv2.line(paper_draw,(100,115),(130,25),255,12)

cv2.circle(scissor,(100,100),60,255,-1)
cv2.line(scissor,pt1,pt2,255,6)
cv2.line(scissor,pt3,pt4,255,6)

cv2.circle(scissor_draw,(100,100),60,255,-1)
cv2.line(scissor_draw,pt1,pt2,255,6)
cv2.line(scissor_draw,pt3,pt4,255,6)

print("Game Guideline : This is one Player game you need to write either rock , paper or scissor and if you want to exit image first click on any image and then press any key to close image..")

while True:

    rock_img = rock.copy()
    paper_img = paper.copy()
    scissor_img = scissor.copy()

    rock_draw_img = rock_draw.copy()
    paper_draw_img = paper_draw.copy()
    scissor_draw_img = scissor_draw.copy()

    computer = random.choice(["rock","paper","scissor"])

    player_1 = input("Enter your choice : ")

    if(player_1.lower() == "rock" and computer == "paper"):
        print(f"Computer choice: {computer}")

        cv2.putText(rock_img,"You loses",
                    (40,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,1)

        cv2.putText(paper_img,"A.I. wins",
                    (40,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,1)

        cv2.imshow("Rock",rock_img)
        cv2.imshow("Paper",paper_img)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        duration = input("To Continue/Quit game press 'Y'/'N' respectively : ")

        if(duration.lower()=="y"):
            continue
        else:
            break

    elif(player_1.lower() == "rock" and computer == "scissor"):

        print(f"Computer choice: {computer}")

        cv2.putText(rock_img,"You wins",
                    (40,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,1)

        cv2.putText(scissor_img,"A.I. loses",
                    (40,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,1)

        cv2.imshow("Scissor",scissor_img)
        cv2.imshow("Rock",rock_img)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        duration = input("To Continue/Quit game press 'Y'/'N' respectively : ")

        if(duration.lower()=="y"):
            continue
        else:
            break

    elif(player_1.lower() == "paper" and computer == "rock"):

        print(f"Computer choice: {computer}")

        cv2.putText(rock_img,"A.I. loses",
                    (40,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,1)

        cv2.putText(paper_img,"You wins",
                    (40,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,1)

        cv2.imshow("Rock",rock_img)
        cv2.imshow("paper",paper_img)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        duration = input("To Continue/Quit game press 'Y'/'N' respectively : ")

        if(duration.lower()=="y"):
            continue
        else:
            break

    elif(player_1.lower() == "scissor" and computer == "rock"):

        print(f"Computer choice: {computer}")

        cv2.putText(scissor_img,"You loses",
                    (40,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,1)

        cv2.putText(rock_img,"A.I. wins",
                    (40,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,1)

        cv2.imshow("Rock",rock_img)
        cv2.imshow("Scissor",scissor_img)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        duration = input("To Continue/Quit game press 'Y'/'N' respectively : ")

        if(duration.lower()=="y"):
            continue
        else:
            break

    elif(player_1.lower() == "scissor" and computer == "paper"):

        print(f"Computer choice: {computer}")

        cv2.putText(paper_img,"A.I. loses",
                    (40,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,1)

        cv2.putText(scissor_img,"You wins",
                    (40,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,1)

        cv2.imshow("Scissor",scissor_img)
        cv2.imshow("paper",paper_img)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        duration = input("To Continue/Quit game press 'Y'/'N' respectively : ")

        if(duration.lower()=="y"):
            continue
        else:
            break


    elif(player_1.lower() == "paper" and computer == "scissor"):
        print(f"Computer choice: {computer}")

        cv2.putText(paper_img,"You loses",
                    (40,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,1)

        cv2.putText(scissor_img,"A.I. wins",
                    (40,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,1)

        cv2.imshow("Scissors",scissor_img)
        cv2.imshow("Paper",paper_img)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        duration = input("To Continue/Quit game press 'Y'/'N' respectively : ")

        if(duration.lower()=="y"):
            continue
        else:
            break

    elif(player_1.lower() == "paper" and computer == "paper"):

        print(f"Computer choice: {computer}")

        cv2.putText(paper_draw_img,"Draw",
                    (50,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,2)

        cv2.imshow("Paper",paper_draw_img)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        duration = input("To Continue/Quit game press 'Y'/'N' respectively : ")

        if(duration.lower()=="y"):
            continue
        else:
            break

    elif(player_1.lower() == "scissor" and computer == "scissor"):

        print(f"Computer choice: {computer}")

        cv2.putText(scissor_draw_img,"Draw",
                    (50,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,2)

        cv2.imshow("Scissor",scissor_draw_img)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        duration = input("To Continue/Quit game press 'Y'/'N' respectively : ")

        if(duration.lower()=="y"):
            continue
        else:
            break

    elif(player_1.lower() == "rock" and computer == "rock"):

        print(f"Computer choice: {computer}")
        cv2.putText(rock_draw_img,"Draw",
                    (50,180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,255,2)

        cv2.imshow("Rock",rock_draw_img)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        duration = input("To Continue game type 'Y'/'N' : ")

        if(duration.lower()=="y"):
            continue
        else:
            break

    elif(player_1.lower() not in ["rock" , "paper" , "scissor"]):
        print("Please read guidelines properly and enter valid input")

cv2.waitKey(0)
cv2.destroyAllWindows()