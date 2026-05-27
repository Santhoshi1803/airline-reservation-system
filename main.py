from flight import Flight
from authenticate import Authenticate

class User:
   def __init__(self):
      self.flight=Flight()
      self.authenticate=Authenticate()
      
      self.authenticate.create_admin("admin","admin@123")
      self.authenticate.create_passenger("Reena","Reena@123")
     

   def admin_menu(self):
      while True:
         print("\n===ADMIN===")
         print("1.LOGIN")
         print("2.ADD FLIGHT DETAILS")
         print("3.VIEW FLIGHT DETAILS")
         print("4.VIEW BOOKED TICKETS DETAILS")
         print("5.EXIT")
         choice=int(input("Enter your choice:  "))

         if choice==1:
             username=input("Enter your username: ")
             password=input("Enter your password: ")
             self.authenticate.login_admin(username,password)
             print("-------------------------------------------")
       
         elif choice==2:
              if self.flight:            
                 self.flight.Add_flight()
                 print("-------------------------------------------")
                 
              else:
                  print("No flight added")
                  print("-------------------------------------------")
             
         elif choice==3:
             self.flight.flight_details()
             print("-------------------------------------------")

       
         elif choice==4:
             if self.flight:
                 self.flight.view_booked_tickets()
                 print("-------------------------------------------")
             else:
                 print("No tickets are booked")
                 print("-------------------------------------------")
       
         elif choice==5:
             print("Logged out successfully")
             print("================================================")
             break
       
         else:
            print("Invalid")
            print("================================================")


   def passenger_menu(self):
      while True:
         print("\n=====PASSENGER=====")
         print("1.LOGIN")
         print("2.BOOK TICKET")
         print("3.VIEW PASSENGER ")
         print("4.VIEW BOOKED TICKET DETAILS")
         print("5.CANCELLATION")
         print("6.EXIT")
         choice=int(input("Enter your choice "))

         if choice==1:
            if choice==1:
             username=input("Enter your username: ")
             password=input("Enter your password: ")
             self.authenticate.login_passenger(username,password)
             print("-------------------------------------------")
         
         elif choice==2:
              self.flight.book_ticket()
              print("-------------------------------------------")
       
        
         elif choice==3:
             self.flight.passenger_detail()
             print("-------------------------------------------")
                  
        
         elif choice==4:
             if self.flight:
                 self.flight.view_booked_tickets()
                 print("-------------------------------------------")
       
             else:
                 print("No tickets are booked")
                 print("-------------------------------------------")
    
         
         elif choice==5:
               self.flight.cancellation()
               print("-------------------------------------------")
       

         elif choice==6:  
               print("Thank you for visiting our website")
               print("================================================")
               break
         else:
            print("Invalid")
            print("================================================")


   def run(self):
      while True:
         print("\n====AIRLINE MANAGEMENT SYSTEM====")
         print("Choose the option below")
         print("1.LOGIN")
         print("2.EXIT")
         choice=int(input("Enter your choice:" ))
         
         if choice==1:
             role= input("Enter your role:" ).lower()
             
             if role=="admin":
                 self.admin_menu()
             elif role=="passenger":
                  self.passenger_menu()
             else:
                 print("Invalid role")
         elif choice==2:
             print("EXIT")
             print("================================================")

             break
         else:
            print("Invalid choice")
            print("================================================")



if __name__=="__main__":            
   user=User()
   user.run()
