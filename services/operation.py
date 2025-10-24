from services.user import User
from services.alerting import Alerting
from services.database import Database
from services.banking_system import Bank
from services.issues import Issues
from services.transaction import Transaction
import time
import sys
import hashlib

class Operation:
    @staticmethod
    def upiUserOperation():
        while True:
            print("1. Signup")
            print("2. Login")
            print("3. Add Bank Details")
            print("4. Transaction")
            print("5. Report an Issue")
            print("6. Logout")
            print("7. Exit")
            option = input("Enter your option(1-7): ")
            if option == '1':
                Operation.signupOperation()
            elif option == '2':
                Operation.loginOperation()
            elif option == '3':
                Bank.bankDetails()
            elif option == '4':
                Transaction.makePaymentNumber()
            elif option == '5':
                Issues.reportIssues()
            elif option == '6':
                User.doLogout()
                break
            elif option == '7':
                break
            else:
                print("Invalid option")

    @staticmethod
    def signupOperation():
        print("Signup here...")
        username = input("Username: ")
        email_address = input("Email address: ")
        password = input("Password: ")
        phone_number = input("Phone number: ")
        location = input("Location: ")
        registered_user = User.doSignup(username, email_address, password, phone_number,location)
        Alerting.signupSuccessMessage(registered_user)

    @staticmethod
    def loginOperation():
        print("Login here...")
        username = input("Username: ")
        password = input("Password: ")
        logged_in_user = User.doLogin(username, password)
        Alerting.loginSuccessMessage(logged_in_user)

    @staticmethod
    def getID():
        db_connection = Database.getDBConnection()
        if db_connection is not None:
            try:
                last_user = db_connection.Credentials.find_one(sort=[('_id', -1)])
                last_id = int(last_user['_id']) if last_user else 0
                return last_id + 1
            except Exception as e:
                return 1
        else:
            return 1
            
    @staticmethod
    def addBankDetailsOperation():
        db_connection = Database.getDBConnection()
        username = input("Username: ")
        names = ["Kotak Mahendira Bank","Indian Bank","Indian Overseas Bank","State Bank of India","ICICI","Maharastra Bank","Tamil Mercantile Bank","Pubjab Bank"]
        print("Bank name references: {}".format(names))
        print("Add Bank Details")
        bank_name = input("Bank name: ")
        ifsc_code = input("IFSC code: ")
        bank_branch = input("Bank branch: ")
        atm_card_number = input("ATM Card number(xxxx-xxxx-xxxx-xxxx): ")
        atm_card_cvv_number = input("ATM Card CVV number: ")
        atm_card_expiry = input("ATM Card expiry (xx/yy): ")
        balance = float(input("Initial balance amount: "))
        upi = username + bank_name + str(atm_card_number) + str(ifsc_code)
        upi_id = hashlib.md5(upi.encode()).hexdigest()[:10]
        bank_details = []
        new_id = Operation.getID()
        try:
            if all(cond is not None for cond in (username,bank_name,ifsc_code,bank_branch,atm_card_number,atm_card_cvv_number,atm_card_expiry,balance)):
                if len(atm_card_number) == 19 and len(atm_card_cvv_number) == 3 and bank_name in names and '-' in atm_card_number and '/' in atm_card_expiry and 0 < balance < 1000000:
                        data = {
                            '_id': new_id,
                            'upi_id': upi_id,
                            'username' : username,
                            'bank_name': bank_name,
                            'ifsc_code': ifsc_code,
                            'bank_branch': bank_branch,
                            'atm_card_number': atm_card_number,
                            'atm_card_cvv_number': atm_card_cvv_number,
                            'atm_card_expiry': atm_card_expiry,
                            'balance': balance                    
                        }
                        bank_details.append(data)
                else:
                    Alerting.fraudMessage()
            else:
                Alerting.fraudMessage()
        except Exception as e:
            print("Error: {}".format(e))
        if bank_details:
            result = db_connection.Credentials.insert_many(bank_details)
            if result:
                Alerting.bankDetailsAddedMessage()
                Operation.generatePinOperation(upi_id)
            else:
                Alerting.fraudMessage()
      
    @staticmethod
    def generatePinOperation(upi_id):
        db_connection = Database.getDBConnection()
        generate_pin = input("Set your UPI Pin(4-digit): ")
        try:
            if generate_pin is not None: 
                if len(generate_pin) == 4:
                    result = db_connection.Credentials.update_one(
                        {'upi_id': upi_id},
                        {'$set': {'pin': generate_pin}}
                    )
                    Alerting.upiPinGenerateSuccessMessage()
                else:
                    print("Error: UPI pin have minimum 4 number")
            else:
                Alerting.fraudMessage()
        except Exception as e:
            print("Error: {}".format(e))

   