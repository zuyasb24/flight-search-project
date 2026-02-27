# Flight Deals Tracker

A Python automation project that searches for flight deals using the Amadeus API and sends notifications when prices drop below a target value.

## 🚀 Features

- Fetches destination data from Google Sheets via Sheety API
- Retrieves live flight offers using the Amadeus API
- Checks direct flights first, then indirect flights if needed
- Sends SMS notifications via Twilio
- Sends email alerts via SMTP

## 🛠 Tech Stack

- Python 3.12
- Requests
- Amadeus Self-Service API
- Sheety (Google Sheets as lightweight database)
- Twilio API
- SMTP (email notifications)
- Environment variables via python-dotenv

##  Project Structure
flight-search-project/
```
├── main.py                  # Orchestrates the workflow
├── data_manager.py          # Handles Sheety API interaction
├── flight_search.py         # Handles Amadeus API interaction
├── flight_data.py           # Parses and selects cheapest flights
├── notification_manager.py  # Handles SMS and email notifications
├── requirements.txt
└── README.md
```
---

## 🔐 Setup Instructions

1. Clone the repository:
git clone https://github.com/zuyasb24/flight-search-project.git
cd flight-search-project

2. Create a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate

3. Install dependencies:
pip install -r requirements.txt

4. Create a `.env` file in the project root and add your credentials:
SHEETY_USERNAME=your_username
SHEETY_PASSWORD=your_password
SHEETY_PRICES_ENDPOINT=https://api.sheety.co/xxxx/flightDeals/prices
SHEETY_USERS_ENDPOINT=https://api.sheety.co/xxxx/flightDeals/users
AMADEUS_API_KEY=your_api_key
AMADEUS_SECRET=your_secret
TWILIO_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
TWILIO_VIRTUAL_NUMBER=+123456789
TWILIO_VERIFIED_NUMBER=+123456789
EMAIL_PROVIDER_SMTP_ADDRESS=smtp.gmail.com
MY_EMAIL=your_email
MY_EMAIL_PASSWORD=your_app_password

5. Run the application:
python main.py
---

## ⚠️ Notes

- This project uses the free tiers of Sheety and Amadeus APIs.
- If monthly API quotas are exceeded, requests may return error responses.
- Environment variables are required for authentication and are not included in this repository for security reasons.

---

## 📌 About

Originally built as part of a Python automation course and later refactored and cleaned up to improve structure, authentication handling, and modular design.

This project demonstrates:

- Working with REST APIs  
- OAuth token handling  
- Basic authentication  
- Environment variable security  
- Separation of concerns in Python applications  
- Error handling for external services  

---