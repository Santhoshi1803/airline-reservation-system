import hashlib
class User:
  def __init__(self,username,password):
     self.username=username
     self.password=hashlib.sha256(password.encode()).hexdigest()

class Authenticate:
  def __init__(self):
     self.passenger_user=[]
     self.admin_user=[]
  
  def create_passenger(self,username,password):
     user=User(username,password)
     self.passenger_user.append(user)
 
  def create_admin(self,username,password):
     user=User(username,password)
     self.admin_user.append(user)
 
  def login_passenger(self,username,password):   
     hash_password=hashlib.sha256(password.encode()).hexdigest()
     for user in self.passenger_user:
         if user.username==username and user.password==hash_password:
             print(f"Welcome {username}")
         else:
            print("Invalid credentials")
    

  def login_admin(self,username,password):
        hash_password=hashlib.sha256(password.encode()).hexdigest()
        for user in self.admin_user:
          if user.username==username and user.password==hash_password:
             print(f"Welcome {username}")
          else:
             print("Invalid credentials")
    