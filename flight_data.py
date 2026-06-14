class FlightData:
    """Structure for flight data returned by SerpApi Google Flights engine."""

    def __init__(self, price, origin_airport, destination_airport, out_date, return_date, stops):
        self.price = price
        self.origin_airport = origin_airport
        self.destination_airport = destination_airport
        self.out_date = out_date
        self.return_date = return_date
        self.stops = stops

def find_cheapest_flight(data, return_date):
    """
    Parses the SerpApi JSON response and returns the cheapest flight found.
    """
    # Combine 'best_flights' and 'other_flights' for a comprehensive search
    if data is None or (not data.get("best_flights") and not data.get("other_flights")):
        return FlightData("N/A", "N/A", "N/A", "N/A", "N/A", "N/A")

    all_flights = data.get("best_flights", []) + data.get("other_flights", [])

    if not all_flights:
        return FlightData("N/A", "N/A", "N/A", "N/A", "N/A", "N/A")

    # Initialize with the first available flight
    first_flight = all_flights[0]
    lowest_price = first_flight.get("price", float('inf'))
    
    # Extract details from the first flight
    try:
        origin = first_flight["flights"][0]["departure_airport"]["id"]
        destination = first_flight["flights"][-1]["arrival_airport"]["id"]
        out_date = first_flight["flights"][0]["departure_airport"]["time"].split(" ")[0]
        nr_stops = len(first_flight["flights"]) - 1
    except (KeyError, IndexError):
        return FlightData("N/A", "N/A", "N/A", "N/A", "N/A", "N/A")

    cheapest_flight = FlightData(lowest_price, origin, destination, out_date, return_date, nr_stops)

    for flight in all_flights:
        try:
            price = flight.get("price")
            if price is None:
                continue
                
            if price < lowest_price:
                lowest_price = price
                origin = flight["flights"][0]["departure_airport"]["id"]
                destination = flight["flights"][-1]["arrival_airport"]["id"]
                out_date = flight["flights"][0]["departure_airport"]["time"].split(" ")[0]
                nr_stops = len(flight["flights"]) - 1
                
                cheapest_flight = FlightData(lowest_price, origin, destination, out_date, return_date, nr_stops)
        except (KeyError, IndexError):
            continue

    return cheapest_flight
