import os
from typing import List
import requests
from dotenv import load_dotenv
from meeting_assistant_flow.types import MeetingTask

load_dotenv()

API_KEY = os.getenv("TRELLO_API_KEY")
TOKEN = os.getenv("TRELLO_TOKEN")
LIST_ID = os.getenv("TRELLO_LIST_ID")

def create_trello_card(task_title, task_description):
    url = "https://api.trello.com/1/cards"
    query = {
        "key": API_KEY,
        "token": TOKEN,
        "idList": LIST_ID,
        "name": task_title,
        "desc": task_description,
    }
    response = requests.post(url, params=query)
    if response.status_code == 200:
        print(f"Task '{task_title}' successfully created in Trello.")
    else:
        print(f"Failed to create task in Trello: {response.text}")
    return response

def save_tasks_to_trello(tasks: List[MeetingTask]):
    for task in tasks:
        if task.name and task.description:
            create_trello_card(task.name, task.description)