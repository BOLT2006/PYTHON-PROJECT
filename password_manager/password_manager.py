import random
import string

password = {}


try:
    with open("password.txt" , "r") as f:
        for line in f:
            website , pwd = line.strip().split(":") 
            password[website] = pwd
except:
    pass

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%&"
    password = "".join(random.choice(chars) for _ in range(8))
    return password

while True:
    print("\n----PERSONAL PASSWORD GENERATOR----")
    print("1.Save Password")
    print("2.View Password")
    print("3.Generate Password")
    print("4.Exit")
    
    choice = input("Enter your choice : ")
        
    if choice == "1":
        site = input("Enter website :")
        pwd = input("Enter password :")
        
        password[site] = pwd
        
        with open("password.txt" , 'w') as  f:
            f.write(f"{site}:{pwd}\n")
            
        print("Saved!")
    elif choice == "2":
            if not password:
                print("NO DATA")
            else:
                for site , pwd in password.items():
                    print(site, ":" ,pwd)
        
    elif choice == "3":
           print("Generated Password",generate_password())
    elif choice == "4":
            print("Exiting...")
            break    
    else:
            print("Invalid-Input")