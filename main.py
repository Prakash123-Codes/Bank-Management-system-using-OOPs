import json
import random
import string
from pathlib import Path




class Bank:
    database = "data.json"
    data = []
    try:
        if Path(database).exists():
            with open(database,"r") as fs:
                data = json.loads(fs.read())
        else:
            print("No such File Exists")


    except Exception as err:
        print(f"The error occured as {err}")
    
    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k = 3)
        num = random.choices(string.digits, k = 3)
        spchr = random.choices("!@#$%^&*", k = 1 )
        id = alpha + num + spchr
        random.shuffle(id)
        return "".join(id)






    

    def createaccount(self):
        info = {
            "name": input("Enter Your name: "),
            "age": int(input("Enter Your age:  ")),
            "Email": input("Enter Your Mail: "),
            "Pin": int(input("Enter Your Pin: ")),
            "AccountNumber": Bank.__accountgenerate(),
            "Balance": 0
        }

        if info["age"] < 18 or len(str(info["Pin"])) != 4:
            print("Sorry You cannot create your account")
        else:
            print("The account has been Created Successfully")
            for i in info:
                print(f"{i} : {info[i]}")
            print("Please Note Down your Account Number")

            Bank.data.append(info)
            Bank.__update()

           





user = Bank()

print("Press 1 for creating an account")
print("Press 2 for Depositing the Money")
print("Press 3 for Withdrawing  the Money")
print("Press 4 for Details")
print("Press 5 for Updating the details")
print("Press 6 for Deleting the Account")


check = int(input("Tell Your Response: "))

if check == 1:
    user.createaccount()