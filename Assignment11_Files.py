#####################################################################################################################33
stations = open("C:/Users/hamla/Downloads/Stations.csv", "r")
lines = stations.readlines()
stations.close()
airports = {}

for row in lines[1:]:  # Skip the header
    row = row.split(",", 3)

    airport_code = row[1].strip().strip('"')
    location = row[3].split('"', 2)[1]  # extract a location "Petersburg, AK" → Petersburg, AK
    city, state = location.rsplit(",", 1)

    if airport_code not in airports:
        airports[airport_code] = (city.strip(), state.strip())


flights=open("C:/Users/hamla/Downloads/Flight_Data.csv", "r")
lines2=flights.readlines()
flights.close()
# Ask how many cities to include in each output file and handle invalid input

while True:
    try:
        desired_count=int(input("Enter the desired number of popular departing/arriving cities to display: "))
        if desired_count <= 0:
            print("Please enter valid positive numbers.")
        break
    except ValueError:
        print("Invalid input. Please enter a valid positive number.")
        pass

# Count departures and arrivals by city and state 

departure={}
arrival={}
for row in lines2[1:]:
    row=row.split(",")
    origin=airports[row[7].strip()]  #get the city name from the airports dictionary using the airport code
    destination=airports[row[8].strip()] #get the city name from the airports dictionary using the airport code
    #creating a dictionary to count the number of flights for each departure and destination
    if origin not in departure:    
        departure[origin]=0
    if destination not in arrival:
        arrival[destination]=0   
    departure[origin]+=1
    arrival[destination]+=1

    
# Sort both lists from highest to lowest flight count
sorted_departure=sorted(departure.items(), key=lambda x: x[1], reverse=True)  #sort the departure dictionary by flight count in descending order    
sorted_arrival=sorted(arrival.items(), key=lambda x: x[1], reverse=True)  #sort the arrival dictionary by flight count in descending order    
#writting the output to the corresponding files.
with open("Popular_Departure_Cities.tsv", "w") as departure_flights:
    departure_flights.write("city\tstate\tcount\n")
    for (city, state), count in sorted_departure[:desired_count]:
        departure_flights.write(f"{city}\t{state}\t{count}\n")  
departure_flights.close()
with open("Popular_Arrival_Cities.tsv", "w") as arrival_flights:
    arrival_flights.write("city\tstate\tcount\n")
    for (city, state), count in sorted_arrival[:desired_count]:
        arrival_flights.write(f"{city}\t{state}\t{count}\n")
arrival_flights.close()
 
