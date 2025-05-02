#BRILLIANT SPORT-TRAINING CENTRE MANAGEMENT SYSTEM



#TEXT COLOR (颜色参考)
"\033[30m黑色\033[0m"    # Black
"\033[31m红色\033[0m"    # Red
"\033[32m绿色\033[0m"    # Green
"\033[33m黄色\033[0m"    # Yellow
"\033[34m蓝色\033[0m"    # Blue
"\033[35m品红色\033[0m"  # Magenta
"\033[36m青色\033[0m"    # Cyan
"\033[37m白色\033[0m"    # White
#\033[30mXX\033[0m (\033 代表加入颜色的开始和结束点, [3Xm 代表颜色的色号, [0m代表停止加入颜色)
#一定要有\033[ 然后结束记得\033[0m
#打在string里面 (也就是 "" 里)

 
   
              



#LOGIN UI
def main():
    print("="*10,"Welcome To Brilliant Sport-Training Centre","="*10)
    if aduser == []:    #admin account not yet created
        print("\033[31m<ADMIN account not created, create an ADMIN account to continue>\033[0m")
        return admin()
    else:   
        print("PLEASE LOGIN TO YOUR ACCOUNT".center(65))
        username = input("Username: ")
        password = input("Password: ")
        if username == aduser[0]:
            if password == adpass[0]:
                print("\033[32m=====Logged in successfully!=====\033[0m".center(65))
                return admin()
            else:
                print("\033[31mUsername or Password has been entered incorrectly. Please try again!\033[0m")
                return main()
                  
        elif username in repuser:
            find = repuser.index(username)
            attempt = 1
            for attempt in range(2):
                if password == reppass[find]:
                    print("\033[32m=====Logged in successfully!=====\033[0m".center(65))
                    return recept()
                else: 
                    print("\033[31mPassword has been entered incorrectly. Please try again!\033[0m")
                    password = input(f"Password [Attempts left : {2 - attempt}]: ")
            print("\033[31mYou've tried logging in too many times. Please try again later!\033[0m")
            print("===== END =====".center(65))
        elif username in coachuser:
            find = coachuser.index(username)
            if password == coachpass[find]:
                print("\033[32m=====Logged in successfully!=====\033[0m".center(65))
                return coach()
            else: 
                print("\033[31mUsername or Password has been entered incorrectly. Please try again!\033[0m")
                return main()
        
        elif username in trnuser:
            find = trnuser.index(username)
            if password == coachpass[find]:
                print("\033[32m=====Logged in successfully!=====\033[0m".center(65))
                return trainee()
            else: 
                print("\033[31mUsername or Password has been entered incorrectly. Please try again!\033[0m")
                return main()
            
        else:
            print("\033[31mUsername or Password has been entered incorrectly. Please try again!\033[0m")
            return main()



#ADMIN UI
aduser = []
adpass = []
num = 0
def admin():
    global num
    print("ADMIN INTERFACE".center(65))
    if aduser == []:    #Admin account not yet created
        print("Please create an ADMIN ACCOUNT".center(65))
        newaduser = input("New Username: ")     #New Username
        aduser.append(newaduser)
        ps = "0"
        while ps == "0":    #New Password 
            newadpass = input("New Password: ")
            newadpass2 = input("Enter your Password again to confirm: ")
            if newadpass2 == newadpass:
                adpass.append(newadpass)
                print("\033[32mADMIN account created successfully!\033[0m")
                ps = "1"
            elif newadpass2 != newadpass:
                print("\033[31mPassword mismatch. Please try again!\033[0m")
    else:   #Admin account created
        print(f"1. Register Coach\n2. Delete Coach\n3. Assign Coach\n4. Register Receptionist\n5. Delete Receptionist\n6. View Monthly Income Report\n7. Update Profile\n8. Log Out")
        num = input("Your choice: ") 
        if num == "1":      #Register Coach
            print("Redirecting to Coach Menagement page...")
            return coach()
        elif num == "2":      #Delete Coach
            print("Redirecting to Coach Management page...")    
            return coach()
        elif num == "3":      #Assign Coach
            print("Redirecting to Sport-Training Management page...")
            return sportassign()
        elif num == "4":      #Register Receptionist
            print("Redirecting to Receptionist Management page...")
            return recept()
        elif num == "5":      #Delete Receptionist
            print("Redirecting to Receptionist Management page...")
            return recept()
        elif num == "6":      #View Monthly Income Report
            print("Redirecting to Income Report page...")
            return incomerep()
        elif num == "7":      #Update profile
            change = "0"
            while change == "0":
                print("1. Change Username\n2. Change Password")
                num2 = input("Your choice: ")
                if num2 == "1":
                    confirmuser = input("Enter your old username to continue: ")
                    if confirmuser == aduser[0]:
                        changeuser = input("Enter your new username: ")
                        aduser[0] = changeuser
                        print("\033[32mUsername changed successfully!\033[0m")
                        change = "1"
                        return admin()
                    else:
                        print("\033[35mThe username that you entered is incorrect. Please try again!\033[0m")
                elif num2 == "2":
                    confirmpass = input("Enter your old password to continue: ")
                    if confirmpass == adpass[0]:
                        changepass = input("Enter your new password: ")
                        adpass[0] = changepass
                        print("\033[32mPassword changed successfully!\033[0m")
                        change = "1"
                        return admin()
                    else:
                        print("\033[35mThe password that you entered is incorrect. Please try again!\033[0m")
        elif num == "8":      #Logout
            logout = input("Confirm Logout?  [yes/no]: ")
            if logout == "yes":
                print("\033[32mLogged out successfully!\033[0m")
                main()
            elif logout == "no":
                admin()
            else:
                print("Please answer according to the question!")
                admin()
        else:
                print("Please answer according to the question!")
                admin()
    main()
    



#RECEPTIONIST UI
repuser = []
reppass = []
def recept():
    if num == "4":          #add Receptionist
        newuser = input("Enter new Receptionist username: ")
        newpass = input("Enter new Receptionist password: ")
        repuser.append(newuser)
        reppass.append(newpass)
        print("\033[32mReceptionist added successfully!\033[0m")
        admin()
    elif num == "5":        #delete Receptionist
        delrep = input("Enter Receptionist username: ")
        if delrep in repuser:
            indrep = repuser.index(delrep)
            repuser.pop(indrep)
            reppass.pop(indrep)
            print("\033[32mReceptionist removed successfully!\033[0m")
        else:
            print("USer not found!")
        admin()
    main()
        



#COACH/TRAINER UI
coachuser = []
coachpass = []
def coach():
    if num == "1":          #add Coach
        newuser = input("Enter new Coach username: ")
        newpass = input("Enter new Coach password: ")
        coachuser.append(newuser)
        coachpass.append(newpass)
        print("\033[32mCoach added successfully!\033[0m")
        admin()
    elif num == "2":        #delete Coach
        delcoach = input("Enter coach username: ")
        indcoach = coachuser.index(delcoach)
        coachuser.pop(indcoach)
        coachpass.pop(indcoach)
        print("\033[32mCoach removed successfully!\033[0m")
        admin()
   



#TRAINEE UI
trnuser = []
trnpass = []
def trainee():
    newuser = input("Enter new Trainee username: ")
    newpass = input("Enter new Trainee password: ")
    trnuser.append(newuser)
    trnpass.append(newpass)
    print("\033[32mTrainee added successfully!\033[0m")
    recept()


#SPORT-TRAINING ASSIGNING (ADMIN)
def sportassign():
    print("sportassign")



#MONTHLY INCOME REPORT (ADMIN)
def incomerep():
    print("incomereport")



#TRAINING PROGRAM ASSIGNING (RECEPTIONIST)
def trainingassign():
    print("trainingassign")


#MODIFY TRAINING PROGRAM (COACH)
def modprogram():
    print("modprogram")



main()

    