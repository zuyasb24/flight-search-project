import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

class DataManager:
    """Handles interaction with the Sheety API (Google Sheets backend)."""

    def __init__(self):

        self._user = os.environ["SHEETY_USERNAME"]
        self._password = os.environ["SHEETY_PASSWORD"]
        self.prices_endpoint = os.environ["SHEETY_PRICES_ENDPOINT"]
        self.users_endpoint = os.environ["SHEETY_USERS_ENDPOINT"]
        self._authorization = HTTPBasicAuth(self._user, self._password)
        self.destination_data = {}
        self.customer_data = {}

    def get_destination_data(self):
        """Fetch destination data (cities, IATA codes, target prices) from Sheety."""

        response = requests.get(url=self.prices_endpoint, auth=self._authorization)
        data = response.json()

        # debug
        if "prices" not in data:
            raise RuntimeError(f"Sheety response missing 'prices'. Status={response.status_code}, body={data}")

        self.destination_data = data["prices"]
        return self.destination_data


    def update_destination_codes(self):
        """Update missing IATA codes in the Google Sheet."""

        for city in self.destination_data:
            new_data = {
                "price": {
                    "iataCode": city["iataCode"]
                }
            }
            response = requests.put(
                url=f"{self.prices_endpoint}/{city['id']}",
                json=new_data,
                auth=self._authorization
            )


    def get_customer_emails(self):
        """Fetch subscribed user email addresses from Sheety."""

        response = requests.get(url=self.users_endpoint, auth=self._authorization)
        data = response.json()
        self.customer_data = data["users"]
        return self.customer_data

