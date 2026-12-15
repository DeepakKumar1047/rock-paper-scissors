# Mini Project 1 : Rock, paper, and scissors.  
import random

computer_choice = random.choice((1,2,3))
dic1 = {
    1 : "Rock",
    2 : "Paper",
    3 : "Scissor"   }
dic2 = {
    "Rock" : 1,
    "Paper" : 2,
    "Scissor" : 3}

My_choice = input("Enter your choice: ")

print(f"YOU CHOOSE :{My_choice} \n COMPUTER CHOOSE :",dic1[computer_choice]  )

if(dic2[My_choice] == computer_choice ):
    print("WOw! \n \t It's DRAW!!!!")
elif(computer_choice ==1 and dic2[My_choice] == 2):
    print("CONGRATS!!YOU WIN")
elif(computer_choice ==1 and dic2[My_choice] == 3):
    print("OOps! YOU LOSE")
elif(computer_choice ==2 and dic2[My_choice] == 1):
    print("OOps!! YOU LOSE")
elif(computer_choice ==2 and dic2[My_choice] == 3):
    print("CONGRATS!! YOU WIN")    
elif(computer_choice ==3 and dic2[My_choice] == 1):
    print("CONGRATS!! YOU WIN")
elif(computer_choice ==3 and dic2[My_choice] == 2):
    print("OOps!! YOU LOSE")
else:
    print("INVALID INPUT \n \t TRy AGAIN>>>>..")