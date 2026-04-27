# # #!/usr/bin/env python
# # import csv
# # import os
# # from typing import List
# # from crewai.flow.flow import Flow, listen, start
# # from pydantic import BaseModel

# # from meeting_assistant_flow.crews.meeting_assistant_crew.meeting_assistant_crew import MeetingAssistantCrew
# # from meeting_assistant_flow.types import MeetingTask
# # from meeting_assistant_flow.utils.slack_helper import send_message_to_channel
# # from meeting_assistant_flow.utils.trello_helper import save_tasks_to_trello

# # class MeetingState(BaseModel):
# #     transcript: str = ""
# #     tasks: List[MeetingTask] = []

# # class MeetingFlow(Flow[MeetingState]):
# #     initial_state = MeetingState

# #     @start()
# #     def load_meeting_notes(self):
# #         print("Loading Meeting Notes...")
# #         try:
# #             with open("meeting_notes.txt", "r") as file:
# #                 self.state.transcript = file.read()
# #         except FileNotFoundError:
# #             print("Error: meeting_notes.txt not found!")

# #     @listen(load_meeting_notes)
# #     def generate_tasks_from_meeting_transcript(self):
# #         print("Kicking off the Meeting Assistant Crew using Ollama...")
# #         # Kickoff returns a CrewOutput object. When using output_pydantic, 
# #         # the structured data is accessible via the 'pydantic' attribute.
# #         output = MeetingAssistantCrew().crew().kickoff(inputs={"transcript": self.state.transcript})
        
# #         # Access the Pydantic object and extract the list of tasks
# #         self.state.tasks = output.pydantic.tasks 
# #         print(f"Generated {len(self.state.tasks)} tasks.")

# #     @listen(generate_tasks_from_meeting_transcript)
# #     def add_tasks_to_trello(self):
# #         print("Adding Tasks to Trello...")
# #         save_tasks_to_trello(self.state.tasks)

# #     @listen(generate_tasks_from_meeting_transcript)
# #     def save_new_tasks_to_csv(self):
# #         print("Saving New Tasks to CSV...")
# #         with open("new_tasks.csv", "w", newline="") as file:
# #             writer = csv.writer(file)
# #             writer.writerow(["Name", "Description"])
# #             for task in self.state.tasks:
# #                 writer.writerow([task.name, task.description])

# #     @listen(generate_tasks_from_meeting_transcript)
# #     def send_slack_notification(self):
# #         print("Sending Slack Notification...")
# #         message = f"🎉 *Meeting Analysis Complete!*\n{len(self.state.tasks)} new tasks have been added to Trello!"
# #         send_message_to_channel(message)

# # if __name__ == "__main__":
# #     meeting_flow = MeetingFlow()
# #     meeting_flow.kickoff()


# import csv
# import os
# from typing import List

# # 🛑 DEBUG PRINT: If you don't see this, the file isn't saved!
# print("🚀 SCRIPT INITIATED: Python is successfully reading main.py!")

# from crewai.flow.flow import Flow, listen, start
# from pydantic import BaseModel

# from meeting_assistant_flow.crews.meeting_assistant_crew.meeting_assistant_crew import MeetingAssistantCrew
# from meeting_assistant_flow.types import MeetingTask
# from meeting_assistant_flow.utils.slack_helper import send_message_to_channel
# from meeting_assistant_flow.utils.trello_helper import save_tasks_to_trello

# class MeetingState(BaseModel):
#     transcript: str = ""
#     tasks: List[MeetingTask] = []

# class MeetingFlow(Flow[MeetingState]):
#     initial_state = MeetingState

#     @start()
#     def load_meeting_notes(self):
#         print("📂 [Step 1] Loading Meeting Notes...")
#         try:
#             with open("meeting_notes.txt", "r") as file:
#                 self.state.transcript = file.read()
#                 print("✅ Transcript loaded successfully!")
#         except FileNotFoundError:
#             print("❌ Error: meeting_notes.txt not found!")

#     @listen(load_meeting_notes)
#     def generate_tasks_from_meeting_transcript(self):
#         print("🤖 [Step 2] Kicking off the CrewAI Agent using Ollama...")
#         output = MeetingAssistantCrew().crew().kickoff(inputs={"transcript": self.state.transcript})
        
#         self.state.tasks = output.pydantic.tasks 
#         print(f"✅ AI successfully extracted {len(self.state.tasks)} tasks.")

#     @listen(generate_tasks_from_meeting_transcript)
#     def add_tasks_to_trello(self):
#         print("📋 [Step 3] Adding Tasks to Trello...")
#         save_tasks_to_trello(self.state.tasks)

#     @listen(generate_tasks_from_meeting_transcript)
#     def save_new_tasks_to_csv(self):
#         print("💾 [Step 4] Saving New Tasks to CSV...")
#         with open("new_tasks.csv", "w", newline="") as file:
#             writer = csv.writer(file)
#             writer.writerow(["Name", "Description"])
#             for task in self.state.tasks:
#                 writer.writerow([task.name, task.description])
#         print("✅ CSV saved successfully!")

#     @listen(generate_tasks_from_meeting_transcript)
#     def send_slack_notification(self):
#         print("💬 [Step 5] Sending Slack Notification...")
#         message = f"🎉 *Meeting Analysis Complete!*\n{len(self.state.tasks)} new tasks have been added to Trello!"
#         send_message_to_channel(message)

# if __name__ == "__main__":
#     print("🚦 ENTERING MAIN BLOCK: Preparing to kickoff the flow...")
#     meeting_flow = MeetingFlow()
#     meeting_flow.kickoff()
#     print("🏁 FLOW COMPLETE: The script has finished running.")


import csv
import os
import uuid
from typing import List

print("🚀 SCRIPT INITIATED: Python is successfully reading main.py!")

from crewai.flow.flow import Flow, listen, start
from pydantic import BaseModel, Field

from meeting_assistant_flow.crews.meeting_assistant_crew.meeting_assistant_crew import MeetingAssistantCrew
from meeting_assistant_flow.types import MeetingTask
from meeting_assistant_flow.utils.slack_helper import send_message_to_channel
from meeting_assistant_flow.utils.trello_helper import save_tasks_to_trello


class MeetingState(BaseModel):
    # This ID field fixes the CrewAI ValueError
    id: str = Field(default_factory=lambda: uuid.uuid4().hex)
    transcript: str = ""
    tasks: List[MeetingTask] = []


class MeetingFlow(Flow[MeetingState]):
    initial_state = MeetingState

    @start()
    def load_meeting_notes(self):
        print("📂 [Step 1] Loading Meeting Notes...")
        try:
            with open("meeting_notes.txt", "r") as file:
                self.state.transcript = file.read()
                print("✅ Transcript loaded successfully!")
        except FileNotFoundError:
            print("❌ Error: meeting_notes.txt not found! Please create it in the root folder.")

    @listen(load_meeting_notes)
    def generate_tasks_from_meeting_transcript(self):
        print("🤖 [Step 2] Kicking off the CrewAI Agent using Ollama...")
        # Kickoff the AI to process the transcript
        output = MeetingAssistantCrew().crew().kickoff(inputs={"transcript": self.state.transcript})
        
        # Save the extracted tasks to our state
        self.state.tasks = output.pydantic.tasks 
        print(f"✅ AI successfully extracted {len(self.state.tasks)} tasks.")

    @listen(generate_tasks_from_meeting_transcript)
    def add_tasks_to_trello(self):
        print("📋 [Step 3] Adding Tasks to Trello...")
        save_tasks_to_trello(self.state.tasks)

    @listen(generate_tasks_from_meeting_transcript)
    def save_new_tasks_to_csv(self):
        print("💾 [Step 4] Saving New Tasks to CSV...")
        with open("new_tasks.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Name", "Description"])
            for task in self.state.tasks:
                writer.writerow([task.name, task.description])
        print("✅ CSV saved successfully!")

    @listen(generate_tasks_from_meeting_transcript)
    def send_slack_notification(self):
        print("💬 [Step 5] Sending Slack Notification...")
        message = f"🎉 *Meeting Analysis Complete!*\n{len(self.state.tasks)} new tasks have been successfully processed and added to Trello!"
        send_message_to_channel(message)


if __name__ == "__main__":
    print("🚦 ENTERING MAIN BLOCK: Preparing to kickoff the flow...")
    meeting_flow = MeetingFlow()
    meeting_flow.kickoff()
    print("🏁 FLOW COMPLETE: The script has finished running.")