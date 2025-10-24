from services.database import Database
from services.alerting import Alerting
import hashlib
import time
import sys

class User:
    is_logged_in = False
    # login_time = 0
    
    @staticmethod
    def getID():
        db_connection = Database.getDBConnection()
        if db_connection is not None:
            try:
                last_user = db_connection.Authenticate.find_one(sort=[('_id', -1)])
                last_id = int(last_user['_id']) if last_user else 0
                return last_id + 1
            except Exception as e:
                return 1
        else:
            return 1

    @staticmethod
    def doSignup(username, email_address, password, phone_number,location):
        db_connection = Database.getDBConnection()
        password = hashlib.md5(password.encode()).hexdigest()
        user_details = []
        new_id = User.getID()
        data = {
            '_id': new_id,
            'username': username,
            'email_address': email_address,
            'password': password,  
            'phone_number': phone_number,
            'location': location 
        }
        user_details.append(data)
        try:
            if all(cond is not None for cond in (new_id,username,email_address,password,phone_number,location)):
                if len(phone_number) == 10:
                    if len(password) >= 8:
                        if '@' in email_address:
                            result = db_connection.Authenticate.insert_many(user_details)
                            return result
                        else:
                            Alerting.fraudMessage()
                    else:
                        print("Error: Minimum password length 8 characters")
                else:
                    Alerting.fraudMessage()
            else:
                print("Please provide user information")
        except Exception as e:
            print("Error: {}".format(e))

    @staticmethod
    def doLogin(username, password):
        db_connection = Database.getDBConnection()
        db_auth = {
            "$or": [
                {"username": username},
                {"email_address": username}
            ]
        }
        result = db_connection.Authenticate.find_one(db_auth)
        if result:
            if hashlib.md5(password.encode()).hexdigest() == result['password']:
                User.is_logged_in = True
                # User.login_time = time.time()
                return result['username']
            else:
                return False
        else:
            return False

    @staticmethod
    def doLogout():
        User.is_logged_in = False
        return Alerting.logoutMessage()