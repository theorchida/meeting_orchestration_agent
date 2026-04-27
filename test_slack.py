import os
from dotenv import load_dotenv
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

load_dotenv()

def test_slack_connection():
    print("💬 Sending test message to Slack...")
    
    slack_token = os.getenv("SLACK_TOKEN")
    channel_id = os.getenv("SLACK_CHANNEL_ID")
    
    client = WebClient(token=slack_token)

    try:
        response = client.chat_postMessage(
            channel=channel_id,
            text="🎉 *Success!* The Meeting Assistant bot is officially connected to Slack!"
        )
        print("✅ SUCCESS! Go check your Slack channel.")
    except SlackApiError as e:
        print(f"FAILED. Here is the error from Slack: {e.response['error']}")

if __name__ == "__main__":
    test_slack_connection()