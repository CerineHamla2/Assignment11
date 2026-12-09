# Assignment11
# Airport Codes and Popular Flight Cities

## Part 1: Map airport codes to cities and states

The program reads `Stations.csv` and creates a dictionary called `airports`. Each key is a three-character airport code, and each value is a tuple containing the city and state. For example, `PSG` maps to `("Petersburg", "AK")`.

## Part 2: Find the most popular departure and arrival cities

The program reads `Flight_Data.csv` and uses the airport dictionary to look up the city and state for each flight’s origin and destination. It counts departures and arrivals separately, then sorts both lists from highest to lowest flight count.

The user enters one number to choose how many cities to include in each output file.

## How to run

1. Put the Python script, `Stations.csv`, and `Flight_Data.csv` in the same folder.
2. Enter `10` when prompted.

## Output files

- `Popular_Departure_Cities.tsv` contains the cities with the most departing flights.
- `Popular_Arrival_Cities.tsv` contains the cities with the most arriving flights.

Both output files are created in the folder you run the program from. Each file has three tab-separated columns: `city`, `state`, and `count`.
