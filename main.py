import time
from datetime import datetime, timedelta
from data_manager import DataManager
from flight_search import FlightSearch
from flight_data import find_cheapest_flight
from notification_manager import NotificationManager

# ==================== Configuration ====================
ORIGIN_CITY_IATA = "LHR" # London Heathrow

def main():
    # Initialize components
    data_manager = DataManager()
    flight_search = FlightSearch()
    notification_manager = NotificationManager()

    # 1. Fetch destination data from spreadsheet
    try:
        sheet_data = data_manager.get_destination_data()
    except Exception as e:
        print(f"Error fetching sheet data: {e}")
        return

    # 2. Define search parameters
    tomorrow = datetime.now() + timedelta(days=1)
    six_months_from_today = datetime.now() + timedelta(days=(6 * 30))
    # Formatting return date for the data parser
    formatted_return_date = six_months_from_today.strftime("%Y-%m-%d")

    # 3. Search for flights for each destination
    for destination in sheet_data:
        print(f"Searching for flights to {destination['city']}...")
        
        # Try searching for direct flights first
        flights = flight_search.check_flights(
            ORIGIN_CITY_IATA,
            destination["iataCode"],
            from_time=tomorrow,
            to_time=six_months_from_today,
            is_direct=True
        )
        
        cheapest_flight = find_cheapest_flight(flights, return_date=formatted_return_date)

        # If no direct flights found, search for indirect flights
        if cheapest_flight.price == "N/A":
            print(f"No direct flights to {destination['city']}. Searching for indirect...")
            flights = flight_search.check_flights(
                ORIGIN_CITY_IATA,
                destination["iataCode"],
                from_time=tomorrow,
                to_time=six_months_from_today,
                is_direct=False
            )
            cheapest_flight = find_cheapest_flight(flights, return_date=formatted_return_date)

        # 4. Compare with lowest price in spreadsheet
        try:
            current_low_price = float(destination["lowestPrice"])
        except (ValueError, TypeError, KeyError):
            current_low_price = float('inf')

        if cheapest_flight.price != "N/A" and cheapest_flight.price < current_low_price:
            print(f"LOWER PRICE FOUND! {destination['city']}: GBP {cheapest_flight.price}")
            
            # Construct notification message
            message = f"Low price alert! Only £{cheapest_flight.price} to fly from " \
                      f"{cheapest_flight.origin_airport} to {cheapest_flight.destination_airport}, " \
                      f"on {cheapest_flight.out_date} until {cheapest_flight.return_date}."
            
            if cheapest_flight.stops > 0:
                message += f"\nFlight has {cheapest_flight.stops} stop(s)."

            # Trigger notifications
            notification_manager.send_whatsapp(message_body=message)
            
            # Update the spreadsheet with the new lowest price
            data_manager.update_lowest_price(destination["id"], cheapest_flight.price)

        # Respect API rate limits (essential for SerpApi)
        time.sleep(2)

if __name__ == "__main__":
    main()
