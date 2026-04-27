import os
import requests
from dotenv import load_dotenv

# Load the keys from your .env file
load_dotenv()

API_KEY = os.getenv("TRELLO_API_KEY")
TOKEN = os.getenv("TRELLO_TOKEN")
LIST_ID = os.getenv("TRELLO_LIST_ID")

def test_trello_connection():
    print("🔄 Sending test card to Trello...")
    
    url = "https://api.trello.com/1/cards"
    query = {
        "key": API_KEY,
        "token": TOKEN,
        "idList": LIST_ID,
        "name": "🚀 Trello Connection Test",
        "desc": "If you are reading this on your board, your API integration is working perfectly!",
    }

    response = requests.post(url, params=query)

    if response.status_code == 200:
        print("✅ SUCCESS! Go check your Trello board. You should see a new task.")
    else:
        print("❌ FAILED. Here is the error from Trello:")
        print(response.text)

if __name__ == "__main__":
    test_trello_connection()