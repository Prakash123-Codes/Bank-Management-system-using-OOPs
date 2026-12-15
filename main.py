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





    def depositmoney(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Please tell your pin number: "))

        userdata = [i for i in Bank.data if i['AccountNumber'] == accnumber and i['Pin'] == pin]

        if not userdata:
            print("Sorry No data is Found")

        else:
            amount = int(input("Enter the amount you want to deposit: "))
            if amount > 10000 or amount <= 0:
                print("Sorry The amount is too much. You can deposit below 10,000")

            else:
                userdata[0]["Balance"] += amount
                Bank.__update()
                print("The amount is deposited Successfully")




    def withdrawmoney(self):
            accnumber = input("Please tell your account number: ")
            pin = int(input("Please tell your pin number: "))

            userdata = [i for i in Bank.data if i['AccountNumber'] == accnumber and i['Pin'] == pin]

            if not userdata:
                print("Sorry No data is Found")

            else:
                amount = int(input("Enter the amount you want to Withdraw: "))
                if userdata[0]["Balance"] < amount:
                    print("Sorry You don't have that much.")

                if amount > 10000 or amount <= 0:
                        print("Sorry The amount is too much. You can Withdraw below 10,000")

                else:
                    userdata[0]["Balance"] -= amount
                    Bank.__update()
                    print("The amount is Withdrew Successfully")



    def showdetails(self):
        accnumber = input("Please tell your account number: ")
        pin = int(input("Please tell your pin number: "))


        userdata = [i for i in Bank.data if i['AccountNumber'] == accnumber and i['Pin'] == pin]
        print("Your Information are \n\n")

        for i in userdata[0]:
            print(f"{i}: {userdata[0][i]}")




    def updatedetails(self):
            accnumber = input("Please tell your account number: ")
            pin = int(input("Please tell your pin number: "))
            
            userdata = [i for i in Bank.data if i['AccountNumber'] == accnumber and i['Pin'] == pin]

            if userdata == False:
                print("No such user Found")

            else:
                print("You Cannot change the age, account number, balance")

                print("Fill the details for change or leave it empty i fno change")

                newdata = {
                    "name": input("Please tell new name or press enter: "),
                    "Email": input("please enter your new email to press enter to escape:  "),
                    "Pin": input("Enter new pin or press enter to escape: ")
                }
                if newdata["name"] == "":
                    newdata["name"] = userdata[0]["name"]
            
                if newdata["Email"] == "":
                    newdata["Email"] = userdata[0]["Email"]
            
                if newdata["Pin"] == "":
                    newdata["Pin"] = userdata[0]["Pin"]

                newdata["age"] = userdata[0]["age"]
                newdata["AccountNumber"] = userdata[0]["AccountNumber"]
                newdata["Balance"] = userdata[0]["Balance"]

                if type(newdata['Pin']) == str:
                    newdata['Pin'] = int(newdata['Pin'])


                for i in newdata:
                    if newdata[i] == userdata[0][i]:
                        continue
                    else:
                        userdata[0][i] = newdata[i]

                Bank.__update()
                print("Details Updated successfully")



    def delete(self):
        accnumber = input("please tell your account number ")
        pin = int(input("please tell your pin aswell "))

        userdata = [i for i in Bank.data if i['accountNo.'] == accnumber and i['pin'] == pin]

        if userdata == False:
            print("No such data exist")
        else:
            check = input("Enter y if you actually want to delete and enter n if you don't")
            if check == 'n' or check == "N":
                pass
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("Account Deleted Successfully")
                Bank.__update()




if __name__ == "__main__":

    user = Bank()

    print("Press 1 for creating an account")
    print("Press 2 for Depositing the Money")
    print("Press 3 for Withdrawing the Money")
    print("Press 4 for Details")
    print("Press 5 for Updating the details")
    print("Press 6 for Deleting the Account")

    check = int(input("Tell Your Response: "))

    if check == 1:
        user.createaccount()

    elif check == 2:
        user.depositmoney()

    elif check == 3:
        user.withdrawmoney()

    elif check == 4:
        user.showdetails()

    elif check == 5:
        user.updatedetails()

    elif check == 6:
        user.delete()
