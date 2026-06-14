# Automated Flight Intelligence: Real-Time Deal Finder & Alert System

![Bot Demo](demo.gif)

## What it does
This system acts as a personal travel intelligence agent. It monitors flight prices to your favorite destinations in real-time, comparing them against your specific budget stored in a Google Sheet. When it finds a deal that beats your target price, it instantly sends you a notification via WhatsApp and SMS so you can book before the price goes back up.

## Demo
[Watch the Flight Dealer in action on Loom](https://www.loom.com/share/7a34bdb7ff8c40acaea0dc445c6fb2a9)

## Why use this?
*   **Zero Effort:** Stop wasting hours searching Google Flights; the bot does it for you every day.
*   **Instant Alerts:** Receive notifications on your phone (WhatsApp/SMS) the moment a price drops.
*   **Data-Driven:** Manage your entire "travel bucket list" and budgets through a simple Google Sheet.
*   **Global Coverage:** Powered by the Google Flights engine via SerpApi for accurate, real-time pricing.

## What's inside
- **Python** (The core engine)
- **SerpApi** (To get real-time data from Google Flights)
- **Sheety** (To manage your travel list via Google Sheets)
- **Twilio** (To send you WhatsApp and SMS alerts)
- **Dotenv** (To keep your API keys and phone numbers private)

## How to use it (100% Foolproof Steps)

### 1. Set up the Project
1.  **Clone this repository:**
    `git clone https://github.com/mergen-web/smart-flight-dealer.git`
2.  **Navigate to the folder:**
    `cd smart-flight-dealer`
3.  **Create a virtual environment (recommended):**
    `python3 -m venv venv`
    *(Then activate it: `source venv/bin/activate` on Mac/Linux or `venv\Scripts\activate` on Windows)*
4.  **Install the tools:**
    `pip install -r requirements.txt`
5.  **Configure environment:**
    Find the file named `.env.example`, make a copy of it, and rename the copy to `.env`.
6.  **Set up API Keys:**
    Open your new `.env` file and fill in your credentials for Sheety, SerpApi, and Twilio.

### 2. Set up your Google Sheet
1.  Create a copy of [this template spreadsheet](https://docs.google.com/spreadsheets/d/1wWEn0GeDE69DeBrITZUZbkte2CuSZc0MbI8vcD0VvQA/edit?usp=sharing).
2.  Add the cities you want to visit and your target budget price.

### 3. Run the Bot
1.  In your terminal, run: `python main.py`
2.  Sit back and watch the script find your next vacation!

## Need help?
If you need help setting this up for your own travel agency or need a custom flight monitoring solution, you can find me on Upwork. I can help you integrate this with other APIs or build custom notification systems.
