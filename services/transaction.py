from services.alerting import Alerting
from services.database import Database
from services.user import User

class Transaction:
    @staticmethod
    def getIDTransaction():
        db_connection = Database.getDBConnection()
        if db_connection is not None:
            try:
                last_user = db_connection.Transaction.find_one(sort=[('_id', -1)])
                last_id = int(last_user['_id']) if last_user else 0
                return last_id + 1
            except Exception as e:
                return 1
        else:
            return 1

    @staticmethod
    def getIDFraud():
        db_connection = Database.getDBConnection()
        if db_connection is not None:
            try:
                last_user = db_connection.Fraud.find_one(sort=[('_id', -1)])
                last_id = int(last_user['_id']) if last_user else 0
                return last_id + 1
            except Exception as e:
                return 1
        else:
            return 1

    @staticmethod
    def makePaymentNumber():
        username = input("Username: ")
        phone_number = input("Phone number: ")
        amount = float(input("Payment amount: "))
        currency_code = input("Currency code(INR): ")
        pin = input("UPI pin: ")
        if all(cond is not None for cond in (username, phone_number, amount, currency_code, pin)):
            if len(pin) == 4 and 0 < amount < 1000000 and len(phone_number) == 10 and currency_code == 'INR':
                    try:
                        db_connection = Database.getDBConnection()
                        transaction_details = []
                        new_id = Transaction.getIDTransaction()
                        if db_connection is not None:
                            transaction_data = {
                                "_id": new_id,
                                "username": username,
                                "transaction": "Success",
                                "amount": amount,
                                "currency_code": currency_code
                            }
                            transaction_details.append(transaction_data)
                            db_connection.Transaction.insert_many(transaction_details)
                            Alerting.successMessage()
                        else:
                            Alerting.databaseConnectionErrorMessage()
                    except Exception as e:
                        print("Error: {}".format(e))
            else:
                try:
                    db_connection = Database.getDBConnection()
                    details = []
                    new_id = Transaction.getIDFraud()
                    if db_connection is not None:
                        data = {
                            "_id": new_id,
                            "username": username,
                            "phone number": phone_number,
                            "amount": amount,
                            "currency_code": currency_code,
                            "pin": pin,
                            "transaction": "Fraud"
                        }
                        details.append(data)
                        db_connection.Fraud.insert_many(details)
                        Alerting.fraudMessage()
                    else:
                        Alerting.databaseConnectionErrorMessage()
                except Exception as e:
                    print("Error: {}".format(e))
        else:
            Alerting.fraudMessage()


