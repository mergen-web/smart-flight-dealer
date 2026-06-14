import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class FlightSearch:
    """Interacts with the SerpApi (Google Flights engine) to find flight data."""

    SERPAPI_ENDPOINT = "https://serpapi.com/search"

    def __init__(self):
        self._api_key = os.getenv("SERPAPI_API_KEY")
        if not self._api_key:
            raise ValueError("SERPAPI_API_KEY not found in environment variables.")

    def check_flights(self, origin_city_code, destination_city_code, from_time, to_time, is_direct=True):
        """
        Searches for flights between two cities using SerpApi Google Flights engine.
        Returns the raw JSON data from the API.
        """
        query = {
            "engine": "google_flights",
            "departure_id": origin_city_code,
            "arrival_id": destination_city_code,
            "outbound_date": from_time.strftime("%Y-%m-%d"),
            "return_date": to_time.strftime("%Y-%m-%d"),
            "type": "1", # Round trip
            "adults": "1",
            "currency": "GBP",
            "api_key": self._api_key,
        }
        
        # In Google Flights engine, 'stops' parameter: 0 for any, 1 for non-stop, 2 for 1 stop or less, etc.
        if is_direct:
            query["stops"] = "1"

        try:
            response = requests.get(url=self.SERPAPI_ENDPOINT, params=query, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            if "error" in data:
                print(f"SerpApi Error: {data['error']}")
                return None
            
            return data
            
        except requests.exceptions.RequestException as e:
            print(f"Request Error in check_flights: {e}")
            return None
