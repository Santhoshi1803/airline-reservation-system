import random
import string

class Flight:
         
   place = ["New delhi"," Chennai", "Mumbai","Bengaluru", "Kolkata","Hyderabad","Kochi","Ahmedabad","Pune","Goa","Jaipur","Lucknow","Thiruvananthapuram","Coimbatore","Bhuvaneswar"]

   def __init__(self):
        self.flights = []
        self.booked_tickets=[]
        self.Passengers=[]
   
        
   def Add_flight(self):
      origin_place,destiny_place=random.sample(self.place,2)
      flight_no ="".join(random.choices(string.ascii_uppercase, k=2)) + "".join(random.choices(string.digits, k=4))
      no_seat=random.randrange(1,99)
      flight ={
                 'Flight_no': flight_no,
                 'no_seat':no_seat,
                 'origin_place':origin_place,
                 'destiny_place':destiny_place
           }
      self.flights.append(flight)
      print(f"Flight {flight['Flight_no']} added successfully.")
   

   def flight_details(self): 
      if not self.flights:
            print("No flights available.")
      else:
        for flight in self.flights:
         print( f"Flight no {flight['Flight_no']} is available from {flight['origin_place']} to {flight['destiny_place']} with {flight['no_seat']} seats")
      
   
   def book_ticket(self):
      if not self.flights:
            print("No flights available")
            return
        
      origin = input("Enter your origin: ")
      destiny = input("Enter your destination: ")

      available_flights = [f for f in self.flights if f['origin_place'] == origin and f['destiny_place'] == destiny]
      if not available_flights:
            print("No flights available for the given route.")
            return
        
      flight = available_flights[0]
      n = int(input("Number of passengers: "))
      for _ in range(n):
            name = input("Enter passenger name: ")
            age = input("Enter passenger age: ")
            passport_number = input("Enter the passport number: ")
            ticket_no = random.randint(1000, 9999)
            flight['no_seat'] -= 1
            self.booked_tickets.append({
                "ticket_no": ticket_no,
                "passenger_name": name,
                "passenger_age" : age,
                "passport_number": passport_number,
                "flight_no": flight['Flight_no'],
                "origin_place": flight['origin_place'],
                "destiny_place": flight['destiny_place']
            })
            print(f"Ticket booked successfully! Ticket Number: {ticket_no}, Passenger: {name}, Flight: {flight['Flight_no']}")
            print("================================================")

  
  
   def passenger_detail(self):
    for ticket in self.booked_tickets:
       print( f"Passenger name is {ticket['passenger_name']},age is {ticket['passenger_age']} and  passport number is {ticket['passport_number']}")

 
   def cancellation(self):
    confirm=input("Do you need to cancel the ticket:  ")
    ticket_no=int(input("Enter your ticket number to cancel the flight: "))
    if confirm=="yes":
          for ticket in self.booked_tickets:
             if ticket['ticket_no']==ticket_no:
                print(f"{ticket['passenger_name']} ticket {ticket['ticket_no']} from {ticket['origin_place']} to {ticket['destiny_place']} has been cancelled")
    else:
        print("Cancellation has been failed")
    

   def view_booked_tickets(self):  
       if not self.booked_tickets:
            print("No tickets have been booked yet.")
            return
       for ticket in self.booked_tickets:
            print(f"Ticket Number: {ticket['ticket_no']}")
            print(f"Passenger Name: {ticket['passenger_name']}")
            print(f"Passport Number: {ticket['passport_number']}")
            print(f"Flight Number: {ticket['flight_no']}")
            print(f"From: {ticket['origin_place']} To: {ticket['destiny_place']}")
            print("================================================")

            