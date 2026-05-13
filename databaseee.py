'''
Qn10

wgt=float(input("enter your weight"))
hgt=float(input("enter your height"))
bmi=wgt/hgt**2
if bmi<18.5:
    print("underweight")
elif 18.5<bmi<25:
    print("normal wight")
elif 25<bmi<35:
    print("over weight ")
else:
    print("you are obese")
print(f"weight:{wgt}\n height:{hgt} \n BMI:{bmi}")'''

'''  
QN 4
username=input("enter your username")
passw=input("enter your password")
if username=="admin"and passw=="ad123":
    print("Access Granted: Faculty Dashboard")
elif  username=="student"and passw=="st2026":
    print("Access Granted: Notes and Practice Questions.")
else:
    print(" Invalid Credentials.Please try again")'''

'''
Qn5

total_purchase=int(input("enter your purchase amount"))
if total_purchase>5000:
    mbership=input("enter y if you have membership else n")
    if mbership=="y":
        save_amt=total_purchase*0.3
        print(f"total price:{total_purchase-save_amt}\nsave amount:{save_amt}")
    else:
        print(f"your total is {total_purchase}")
else:
        print(f"your total is {total_purchase}")'''

'''
Qn6

print("welcome to the magic forest")
stg_1=input("enter direction 'north' or 'south'").lower()
if stg_1=="north":
    stg_2=input("enter'c' to cross the rever and 'f' to follow path")
    if stg_2=="f":
        stg_3=input("choose fairy, orgey,or elf")
        if stg_3=="elf":
            print("you win")
        else:
            print("game over")
    else:
            print("game over")
else:
            print("game over")'''

'''Qn7

color=input("enter red, green or yellow")
col_dic={"red":"stop", "yellow":"get ready","green":"go"}
if color.lower() in col_dic:
    print(col_dic[color.lower()])
else: print('invalid color')'''


'''
Qn14

age = int(input("enter age:"))
gender = input("enter gender (M/F):")
days = int(input("enter number of days:"))

if age >= 18 and age < 30:
    if gender == "M":
        wage = 700
    else:
        wage = 750
elif age >= 30 and age <= 40:
    if gender == "M":
        wage = 800
    else:
        wage = 850
else:
    print("Age not in wage range.")

if wage > 0:
    total = wage * days
    print("Total wages =", total)'''

'''
Qn17


choice={1:"rock",2:"paper",3:"scissor"}
playr1=input("enter your choice 1, 'rock',paper or 'scissor'").lower()
playr2=input("enter your choice 2, 'rock',paper or 'scissor'").lower()
if playr1 in choice.values() and playr2 in choice.values():
    if playr2==playr1:
        print("tie")
    elif playr1==choice[1] and playr2==choice[2]:
        print("playr2 wins")
    elif playr1==choice[2] and playr2==choice[1]:
        print("playr1 wins")
    elif playr1==choice[2] and playr2==choice[3]:
        print("playr2 wins")
    elif playr1==choice[3] and playr2==choice[2]:
        print("playr1 wins")
    elif playr1==choice[1] and playr2==choice[3]:
        print("playr1 wins")
    elif playr1==choice[3] and playr2==choice[1]:
        print("playr2 wins")
else:
    print("invalid input ")'''

'''
Qn 16
usage = float(input("Enter electricity usage in units: "))

if usage < 100:
    cost = usage * 5
elif usage <= 300:
    cost = (100 * 5) + (usage - 100) * 8
else:
    cost = (100 * 5) + (200 * 8) + (usage - 300) * 10

print(f"Total cost: Rs {cost}")
'''


'''
Qn20

earth_weight = float(input("Enter your Earth weight: "))
planet_number = int(input("Enter planet number (1-7): "))

if planet_number == 1:
    destination_weight = earth_weight * 0.38
    print(f"Your weight on Mercury is: {destination_weight}")
elif planet_number == 2:
    destination_weight = earth_weight * 0.91
    print(f"Your weight on Venus is: {destination_weight}")
elif planet_number == 3:
    destination_weight = earth_weight * 0.38
    print(f"Your weight on Mars is: {destination_weight}")
elif planet_number == 4:
    destination_weight = earth_weight * 2.53
    print(f"Your weight on Jupiter is: {destination_weight}")
elif planet_number == 5:
    destination_weight = earth_weight * 1.07
    print(f"Your weight on Saturn is: {destination_weight}")
elif planet_number == 6:
    destination_weight = earth_weight * 0.89
    print(f"Your weight on Uranus is: {destination_weight}")
elif planet_number == 7:
    destination_weight = earth_weight * 1.14
    print(f"Your weight on Neptune is: {destination_weight}")
else:
    print("Invalid planet number")'''


'''
     Login form:

first_name=input("enter your first name:")
if first_name=="":
    print("it cannot be empty")
    is_first_name_valid=False
elif not first_name.isalpha():
    print("enter only alphabets")
    is_first_name_valid=False 
else:
     is_first_name_valid=True 

last_name=input("enter your last name:")
if last_name=="":
    print("it cannot be empty")
    is_last_name_valid=False
elif not last_name.isalpha():
    print("enter only alphabets")
    is_last_name_valid=False 
else:
     is_last_name_valid=True 

email=input("enter your emailaddress:")
if email=="":
    print("it cannot be empty")
    is_email_valid=False

elif not "@" in email and not"." in email:
    print("it must contain '@'and '.'")
    is_email_valid=False
else:
    is_email_valid=True
re_email=input("Re-inter your email")
if re_email==email: is_re_email_valid=True

new_password=input("enter your password")
if new_password=="":
    print("password cannot be empty")
    is_new_password_valid=False
elif not len(new_password)>=6:
    print("the password must be of minimum 6 character")
    is_new_password_valid=False
else:
    is_new_password_valid=True

if is_first_name_valid==True and is_last_name_valid==True and is_email_valid==True and is_re_email_valid==True and is_new_password_valid==True:
    print("login successfull")
else:
    print("log in failed")'''