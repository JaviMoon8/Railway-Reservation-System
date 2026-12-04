import mysql.connector
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_MYSQL_PASSWORD",
    database="RAILWAY_RESERVATION"
)
cur = con.cursor()
while True:
    print("\n===== RAILWAY RESERVATION SYSTEM =====")
    print("1. Search Trains")
    print("2. Book Ticket")
    print("3. View Ticket")
    print("4. Cancel Ticket")
    print("5. View All Bookings")
    print("6. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        print("\n----- SEARCH TRAINS -----")
        source = input("Enter Source: ")
        destination = input("Enter Destination: ")
        query = """SELECT * FROM TRAINS
WHERE LOWER(Source) = LOWER(%s)
AND LOWER(Destination) = LOWER(%s)"""
        cur.execute(query, (source, destination))
        trains = cur.fetchall()
        if trains:
            print("\nAvailable Trains:")
            for train in trains:
                print("----------------------------")
                print("Train Number:", train[0])
                print("Train Name:", train[1])
                print("Source:", train[2])
                print("Destination:", train[3])
                print("Departure:", train[4])
                print("Arrival:", train[5])
                print("Available Seats:", train[7])
                print("Fare:", train[8])
        else:
            print("No trains found!")
    elif choice == "2":
        print("\n------ BOOK TICKET ------")
        train_no = int(input("Enter Train Number: "))
        cur.execute("SELECT * FROM TRAINS WHERE Train_No = %s", (train_no,))
        train = cur.fetchone()
        if train:
            print("Train Name:", train[1])
            print("Available Seats:", train[7])
            print("Fare per Seat:", train[8])
            seats = int(input("Enter Number of Seats: "))
            if seats <= 0:
                print("Invalid number of seats!")
            elif seats > train[7]:
                print("Not enough seats available!")
            else:
                name = input("Enter Passenger Name: ")
                age = int(input("Enter Age: "))
                gender = input("Enter Gender: ")
                phone = input("Enter Phone Number: ")
                journey_date = input("Enter Journey Date (YYYY-MM-DD): ")
                total_fare = train[8] * seats
                import uuid
                pnr = uuid.uuid4().hex[:10].upper()
                cur.execute("""INSERT INTO PASSENGERS
                              (Passenger_Name, Age, Gender, Phone)
                               VALUES (%s, %s, %s, %s) """,
                              (name, age, gender, phone))
                passenger_id = cur.lastrowid
                cur.execute(""" INSERT INTO BOOKINGS
                               (PNR, Passenger_ID, Train_No, Journey_Date,
                                No_of_Seats, Total_Fare, Booking_Status)
                                VALUES (%s, %s, %s, %s, %s, %s, %s)
                        """, (pnr, passenger_id, train_no, journey_date,
                              seats, total_fare, "Booked"))
                cur.execute(""" UPDATE TRAINS
                                SET Available_Seats = Available_Seats - %s
                                WHERE Train_No = %s
                          """, (seats, train_no))
                con.commit()
                print("\nTICKET BOOKED SUCCESSFULLY!")
                print("PNR Number:", pnr)
                print("Passenger Name:", name)
                print("Train Name:", train[1])
                print("Journey Date:", journey_date)
                print("Number of Seats:", seats)
                print("Total Fare: Rs.", total_fare)
        else:
            print("Train not found!")
    elif choice == "3":
        print("\n------ VIEW TICKET ------")
        pnr = input("Enter PNR Number: ")
        cur.execute("""
            SELECT BOOKINGS.PNR, PASSENGERS.Passenger_Name,
            TRAINS.Train_Name, TRAINS.Source, TRAINS.Destination,
            BOOKINGS.Journey_Date, BOOKINGS.No_of_Seats,
            BOOKINGS.Total_Fare, BOOKINGS.Booking_Status
            FROM BOOKINGS JOIN PASSENGERS
            ON BOOKINGS.Passenger_ID = PASSENGERS.Passenger_ID
            JOIN TRAINS
            ON BOOKINGS.Train_No = TRAINS.Train_No
            WHERE BOOKINGS.PNR = %s
        """, (pnr,))
        ticket = cur.fetchone()
        if ticket:
            print("\n----- TICKET DETAILS -----")
            print("PNR:", ticket[0])
            print("Passenger Name:", ticket[1])
            print("Train Name:", ticket[2])
            print("Source:", ticket[3])
            print("Destination:", ticket[4])
            print("Journey Date:", ticket[5])
            print("Number of Seats:", ticket[6])
            print("Total Fare: Rs.", ticket[7])
            print("Booking Status:", ticket[8])
        else:
            print("Ticket not found!")
    elif choice == "4":
        print("\n------ CANCEL TICKET ------")
        pnr = input("Enter PNR Number: ")
        cur.execute(
            "SELECT Train_No, No_of_Seats, Booking_Status FROM BOOKINGS WHERE PNR = %s",
            (pnr,)
        )
        booking = cur.fetchone()
        if booking:
            if booking[2] == "Booked":
                cur.execute("""
                               UPDATE BOOKINGS
                               SET Booking_Status = 'Cancelled'
                               WHERE PNR = %s
                               """, (pnr,))
                cur.execute("""
                               UPDATE TRAINS
                               SET Available_Seats = Available_Seats + %s
                               WHERE Train_No = %s
                               """, (booking[1], booking[0]))
                con.commit()
                print("Ticket cancelled successfully!")
                print("PNR:", pnr)
            else:
                print("This ticket is already cancelled!")
        else:
             print("Invalid PNR! Ticket not found.")
    elif choice == "5":
        print("\n------ ALL BOOKINGS ------")
        cur.execute("""
            SELECT BOOKINGS.PNR,
                      PASSENGERS.Passenger_Name,
                      TRAINS.Train_Name,
                      BOOKINGS.Journey_Date,
                      BOOKINGS.No_of_Seats,
                      BOOKINGS.Total_Fare,
                      BOOKINGS.Booking_Status
            FROM BOOKINGS
            JOIN PASSENGERS
            ON BOOKINGS.Passenger_ID = PASSENGERS.Passenger_ID
            JOIN TRAINS
            ON BOOKINGS.Train_No = TRAINS.Train_No
        """)
        bookings = cur.fetchall()
        if bookings:
            for booking in bookings:
                print("\n----------------------------")
                print("PNR:", booking[0])
                print("Passenger Name:", booking[1])
                print("Train Name:", booking[2])
                print("Journey Date:", booking[3])
                print("Number of Seats:", booking[4])
                print("Total Fare: Rs.", booking[5])
                print("Booking Status:", booking[6])
        else:
            print("No bookings found!")
    elif choice == "6":         
        print("Thank you for using Railway Reservation System!")
        break
    else:
        print("Invalid choice! Try again.")
cur.close()
con.close()
