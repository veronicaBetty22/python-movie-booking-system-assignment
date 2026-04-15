
TOTAL_SEATS = 350
remaining_seats = TOTAL_SEATS

total_bookings = 0
tickets_sold = 0
rejected_bookings = 0

while True:
    print("\nAvailable seats:", remaining_seats)
    
    tickets = int(input("Enter number of tickets (0 to exit): "))
    
   
    if tickets == 0:
        break
    
 
    if tickets < 1 or tickets > 15:
        print("INVALID INPUT - You can book 1 to 15 tickets only")
        continue  # skip invalid input
    
   
    if tickets > remaining_seats:
        print("BOOKING REJECTED - Not enough seats available")
        rejected_bookings += 1
        continue
    
    valid = True
    

    for i in range(tickets):
        age = int(input(f"Enter age for person {i+1}: "))
        
        if age < 12:
            valid = False
    
    if not valid:
        print("BOOKING REJECTED - Age restriction")
        rejected_bookings += 1
        continue
  
    print(f"BOOKING CONFIRMED - {tickets} tickets")
    
    total_bookings += 1
    tickets_sold += tickets
    remaining_seats -= tickets
    
    
    if remaining_seats == 0:
        print("Theatre is FULL")
        break

print("\n===== FINAL REPORT =====")
print("Total Bookings:", total_bookings)
print("Total Tickets Sold:", tickets_sold)
print("Rejected Bookings:", rejected_bookings)
print("Remaining Seats:", remaining_seats)