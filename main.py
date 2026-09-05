import re

#Username and password authorization

#================================ 
#rules for making the password         
#================================   
def checkValidPassword():
    try:
        for i in range(3):
                    
            password = input('Please Create a password\n1.Start with special character(!@#$%^&, between one to five characters)\n2.Ends from two to ten digits or characters: ') 

            pattern = r'^[!@#$%^&]{1,5}[0-9|a-z|A-Z]{2,10}$'
            
            Isvalid = re.match(pattern,password)
            
            if(Isvalid):
                return password
            else:
                print('easy pass')
    except:
        print('Something went wrong in check password')
  
#================================ 
#read text file and set use info         
#================================                 
def readTheTextFile() :
    userInfo = []
    try:
        with open("user.txt","r") as file:
            for line in file:
               userName ,password = line.split(':')
               userInfo.append([userName,password.strip()]) 
    except:
        print("Something went wrong when opening the file")  
       
    return userInfo

#================================ 
#add information to the text file           
#================================                  
def appendTheTextFile(userName,password):
    try:
        with open("user.txt","a") as file:
            file.write(f'\n{userName}:{password}')
    except:
        print('Something went wrong in add to file')    
                
#================================ 
#write the list of the usern info        
#================================   
def writeTheTextFile(userinfo):
    try:    
        with open("user.txt","w") as file:
            for user in userinfo:
                file.write(f'{user[0]}:{user[1]}\n')
    except:
        print('Something went wrong in write the file')
        
userInfo = readTheTextFile()

#================================ 
#welcomo
#1: sign up
#2: login
#3: list of user
#4: Exit
#================================  

print('\t\t\t\t\tWelcome To My Application')

while(True):
    try:
        print('-'*100)
        options = input('1.Sign up\n2.Login \n3.Show the List of User\n4.Exit\nChose one of the numbers:')
        
        match options:
            
            #================================ 
            #sign up          
            #================================  
            case '1':  

                username = input('Please create your Username: ')    
                    
                password = checkValidPassword()

                password2 = input('Please add your password again: ')

                if password != password2:
                    for i in range(3):
                        
                        print('Please try again!') 
                        password2 = input('Please add the password again: ')
                        
                        if password == password2:
                            print('Password created!')
                            break

                else:
                    print('Password created!')
                
                if password2 == password:
                        userInfo.append([username,password]) 
                  
                        appendTheTextFile(username,password)    
                        
            #================================ 
            #login and change password          
            #================================              
            case '2':
                for x in range(3):
                    loginUser = input('Username: ')
                    loginPassword = input('Password: ')
                    
                    foundUser = False
                    userIndex = 0
                    for i,user in enumerate(userInfo):
                        if user[0] == loginUser and user[1] == loginPassword:
                            print('successful!')
                            foundUser = True
                            userIndex = i
                            isChangePassword = input('would you like to change the password?(Y): ')
                            

                            if isChangePassword == 'Y':
                                   
                                newPassword = checkValidPassword()

                                userInfo[userIndex][1] = newPassword
                                
                                writeTheTextFile(userInfo)

                                print('New password is set')
                            break    
                               
                    if foundUser == False:
                        print('password or username is invalid! Please try again.')
                    else:
                        break          
                    
            #================================ 
            #list of the users          
            #================================                      
            case '3':  
                for user in userInfo:
                        print(f'{user[0]} : {user[1]}')
            
            #================================ 
            #exit          
            #================================     
            case '4':
                break        
            
            #================================ 
            #error massage        
            #================================      
            case _:
                print('your answer is invalid')
    except:
        print('Something went wrong')