
# 🤖 Local Multi-Agent Meeting Assistant

An automated, privacy-first AI orchestration pipeline that utilizes a **Local Multi-Agent System (A2A)** to process meeting transcripts. It intelligently extracts action items, formats them into structured data, and automatically pushes them to Trello and Slack—running entirely on local LLMs with zero API costs.

## 🚀 The Value Proposition
Post-meeting admin work is tedious. This tool acts as an automated project manager. By simply dropping a raw meeting transcript into the project, a team of specialized AI agents takes over to summarize the meeting, extract deliverables, assign tasks, and notify the team across external platforms.

---

## 🧠 System Architecture & Components

This project is built on a modern "Orchestrator + LLM" architecture, carefully separating the "thinking" from the "doing."

* **The Engine (Ollama + Llama 3):** This is the "brain." By running Ollama locally, we replaced the need for an external API like OpenAI. It processes the text, performs logical reasoning, and ensures 100% data privacy.
* **The Orchestrator (CrewAI Flows):** This is the "manager." Specifically, we used CrewAI's `@start` and `@listen` decorators to create a strictly ordered pipeline.
* **The Data Enforcer (Pydantic):** The `MeetingTask` class forces the AI to stop "chatting" and strictly return a structured JSON array (Name and Description) that the Python code can reliably read.
* **The Integrations (Python `requests` & `slack_sdk`):** These are the "hands." Standard Python scripts take the AI's validated data and physically push it to external platforms.
* **Secure by Design:** We used *Standard API Requests via Orchestration*. The AI agent doesn't actually "know" how to use Trello or Slack, nor does it have tool-calling access to the web. It just outputs text. The Python orchestrator (`main.py`) makes the standard REST API calls (`requests.post`). The AI remains completely isolated from the internet!

---

## 🖥️ What to Expect in the Terminal

Because this project uses a true **Agent-to-Agent (A2A)** assembly line with `verbose=True` enabled, the terminal output is highly interactive. When you run the project, you will see:

1. **The Orchestrator Starting:** Python initializing the environment and loading `meeting_notes.txt`.
2. **Agent 1 (The Note Taker):** Actively "thinking" and typing out a high-level summary of the raw transcript.
3. **Agent 2 (The Task Master):** Taking Agent 1's summary and explicitly picking out the actionable items.
4. **Agent 3 (The QA Reviewer):** Taking those items and formatting them into a strict JSON block.
5. **Execution Logs:** Standard Python print statements confirming the successful CSV backup, Trello card creation, and Slack notification dispatch.

---

## 🛠️ Local Installation & Setup

### Prerequisites
1. Install [Ollama](https://ollama.com/) and pull the Llama 3 model: `ollama pull llama3`
2. Obtain a free **Trello API Key & Token** and your Board's List ID.
3. Obtain a free **Slack Bot OAuth Token** (with `chat:write` permissions) and a Channel ID.

### Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/theorchida/meeting_assistant_flow.git](https://github.com/theorchida/meeting_assistant_flow.git)
   cd meeting_assistant_flow
   ```
2. Create a virtual environment & install dependencies:
    ```python
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    pip install crewai litellm pydantic slack_sdk requests python-dotenv
    ```

3. Create a .env file. Copy the text from 'env_file_text.txt' and replace the plaxeholders with your actual API keys.

4. Run ollama and main.py
    ```python
    ollama run llama3
    python main.py
    ````

#### Developer Tricks and Shortcuts


* During development, we utilized a few clever shortcuts to bypass common API and environment headaches:

* Finding the Trello List ID (The .json Trick): Trello's UI hides List IDs. We bypassed the API entirely by adding .json to the end of our Trello board URL (e.g., trello.com/b/boardID/name.json), using Ctrl+F to find the list name, and copying the "id" string right next to it.

* Bypassing Slack Admin Approvals: If your primary Slack workspace restricts app creation, simply go to slack.com/get-started and spin up a free, personal "Developer Workspace". You become the Admin instantly, allowing you to generate bot tokens (xoxb-) without waiting for approvals.

* Forcing Strict JSON: Open-source models can sometimes hallucinate conversational text alongside JSON data. By attaching a Pydantic BaseModel directly to the final CrewAI Task (output_pydantic=MeetingTaskList), we forced the orchestration layer to validate and clean the output before passing it to our REST APIs.




