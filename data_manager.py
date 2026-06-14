import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

class DataManager:
    """Handles all data interactions with the Sheety API (Google Sheets)."""
    
    def __init__(self):
        self.prices_endpoint = os.getenv("SHEETY_PRICES_ENDPOINT")
        self.users_endpoint = os.getenv("SHEETY_USERS_ENDPOINT")
        self.username = os.getenv("SHEETY_USERNAME")
        self.password = os.getenv("SHEETY_PASSWORD")
        self.auth = HTTPBasicAuth(self.username, self.password)
        self.destination_data = {}

    def get_destination_data(self):
        """Retrieves destination information (city, IATA code, lowest price) from the sheet."""
        response = requests.get(url=self.prices_endpoint, auth=self.auth)
        response.raise_for_status()
        self.destination_data = response.json()["prices"]
        return self.destination_data

    def update_destination_codes(self):
        """Updates IATA codes in the sheet if they are missing."""
        for city in self.destination_data:
            new_data = {"price": {"iataCode": city["iataCode"]}}
            response = requests.put(
                url=f"{self.prices_endpoint}/{city['id']}",
                json=new_data,
                auth=self.auth
            )
            if response.status_code == 200:
                print(f"IATA code updated for {city['city']}")

    def update_lowest_price(self, city_id, new_price):
        """Updates the lowest price for a specific city in the sheet."""
        new_data = {"price": {"lowestPrice": new_price}}
        response = requests.put(
            url=f"{self.prices_endpoint}/{city_id}",
            json=new_data,
            auth=self.auth
        )
        if response.status_code == 200:
            print("Successfully updated the new low price in your spreadsheet.")

    def get_customer_emails(self):
        """Retrieves customer email addresses for notifications."""
        response = requests.get(url=self.users_endpoint, auth=self.auth)
        data = response.json()
        self.customer_data = data["users"]
        return self.customer_data
