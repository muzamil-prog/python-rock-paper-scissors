print("user can only choice only these choise which are( papaer,  scissors, rock)")
user_score=0
computer_score=0
while True:
     user_choice=input("enter your choice:  ")
     if(user_choice=='quit'):
         print('Thanks for playing the game')
         break
      
     import random
     choice=['rock', 'paper', 'scissors']
     computer_choice=random.choice(choice)
     if(user_choice  not in choice):
         print("Invalid choice")
     elif(user_choice==computer_choice):
         print('draw')   
     elif((user_choice=='rock' and computer_choice=='paper') or     (user_choice=='paper' and computer_choice=='scissors') or      (user_choice=='scissors' and computer_choice=='rock')):
         print('computer win')
         computer_score+=1     
     else:
         print('user win')
         user_score+=1 
     print('User score are:', user_score)
     print('computer score are: ', computer_score)   