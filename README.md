# 🖊️ HR Employee Handbook Manager

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-app-FF4B4B?logo=streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-API-412991?logo=openai&logoColor=white)
![License](https://img.shields.io/badge/License-CC_Attribution_NonCommercial_4.0_International-green)

This repository contains the code of a web application built with the [Streamlit](https://streamlit.io/) framework. It allows a fictitious HR professional to chat with an [OpenAI](https://openai.com/) LLM that can use custom tools to read, create, edit, and delete sections of a company's employee handbook, as well as look up contact information in a team directory. Every tool the assistant uses is displayed in the chat, so you can see exactly what it did and with what arguments.

> View the deployed application here: [HR Employee Handbook Manager](https://augmented-llm-writing-app-2g6fess8zhzhzf3we6hncm.streamlit.app)

## 🗂️ Table of Contents

- [Description](#-description)
- [Features](#-features)
- [Sample Screenshots](#-sample-screenshots)
- [Installation/Usage](#-installationusage)
- [Technologies](#-technologies)
- [Limitations/Shortcomings](#-limitationsshortcomings)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)

## 📖 Description

The **HR Employee Handbook Manager** is a [Streamlit](https://streamlit.io/) web application that demonstrates an *augmented LLM*: a chat assistant that doesn't just talk, but takes action. Using OpenAI's tool calling, the `gpt-4o-mini` model decides when a request needs one of the app's custom tools. Next, the tool runs against the handbook section files or team directory, and the result is handed back to the model to write its final answer.

Ask it to summarize a section, draft a new one, revise an existing one, or find out who to contact about a topic. The assistant carries out the work and shows you the tool call behind each answer.

## ✨ Features

- 💬 **Conversational chat interface** powered by OpenAI's `gpt-4o-mini`, with the conversation kept for the whole session
- 🔧 **Four custom tools** the assistant can choose to use on its own:
  - 📖 `read_section`: read the contents of a handbook section
  - ✍️ `write_section`: create a new section or revise an existing one
  - 🗑️ `delete_section`: remove a section
  - 📇 `lookup_contact`: look up people and teams (e.g., Jane Doe, Jack Doe, HR Director, IT Support, Safety Director) in the team directory by name or job title
- 🧠 **Built-in safeguards** written into the tool instructions: the assistant confirms the section number before creating a section, deletes only when you're certain, and keeps un-revised text intact when editing
- 🔍 **Transparent tool execution**: a callout shows the tool name, its input arguments, and its output for every tool call
- 🧩 **Modular tool design**: adding a new tool only takes a new file in `tools/` plus two registry entries in `handler.py`
- 💡 **Built-in example prompts** and a sidebar overview to help you get started
- 🚦 **Rate limiting**: up to 10 sent messages per minute, with a countdown shown when the limit has been reached
- 🛡️ **Input guardrails**: a 256-character message limit plus an on-screen reminder not to share confidential or sensitive information
- ⏳ **Loading indicator and error display** while the assistant works or if a request fails
- 🔐 **API key kept out of the code and this repository** using Streamlit's secrets mechanism

## 📸 Sample Screenshots

<img src="./figures/overview.png" alt="Overview and instructions" height="auto" width="auto" />
<br><br>
<img src="./figures/tool_access.png" alt="Accessible tool descriptions" height="auto" width="auto" />
<br><br>
<img src="./figures/contact_lookup.png" alt="Directory lookup by name" height="auto" width="auto" />
<br><br>
<img src="./figures/job_title_lookup.png" alt="Directory lookup by job title" height="auto" width="auto" />
<br><br>
<img src="./figures/delete_section.png" alt="Delete section tool" height="auto" width="auto" />

## 🚀 Installation/Usage

### 📋 Requirements

- **Python 3.11+** (`streamlit` requires >= 3.11.0)
- **pip** (or another Python package manager, but pip is recommended)
- An **OpenAI API key** (usage may incur costs on your OpenAI account)
- An Internet connection

**Python packages** (pinned to patch/security updates only in `requirements.txt`):

| Package | Version |
|---|---|
| openai | ~=3.76.1 |
| streamlit | ~=1.69.0 |

### 🏗️ Project Structure

```
.
├── .streamlit/ (optional)
│   └── secrets.toml # Your OpenAI API key (never commit your API key!)
├── content/
│   ├── section_1.txt # Handbook section: Welcome
│   ├── section_2.txt # Handbook section: IT Setup and Security
│   └── team_directory.json # Contacts used by lookup_contact
├── figures/ # Screenshots for README
├── tools/
│   ├── __init__.py
│   ├── handler.py # Completion + tool call handling, tool registry
│   ├── read_section.py
│   ├── write_section.py
│   ├── delete_section.py
│   └── lookup_contact.py
├── app.py # Main application
├── components.py # UI components
├── utils.py # Helpers and rate limiting
├── requirements.txt # Dependencies
└── README.md # Project description
```

### 🛠️ Installation

1. **Clone or download** the project, then move into its folder:
   ```bash
   cd <project-folder>
   ```
2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   ```
3. **Activate it:**
   ```bash
   # macOS / Linux
   source .venv/bin/activate

   # Windows
   .venv\Scripts\activate
   ```
4. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
5. **Add your OpenAI API key** using *one* of the following methods:

   **Option A: Streamlit secrets** 🔐 *(recommended)*

   Create a `.streamlit/secrets.toml` file:
   ```toml
   openai_api_key = "your-api-key-here"
   ```

   **Option B: Environment variable** 🌍

   Set the key in your environment, then read it at runtime with the `os` module, from an `.env` file with `load_dotenv`, or another preferred method. To set in a terminal session:
   ```bash
   # macOS / Linux
   export OPENAI_API_KEY="your-api-key-here"

   # Windows (PowerShell)
   $env:OPENAI_API_KEY="your-api-key-here"
   ```

   > ⚠️ Always keep your key out of version control so it is never exposed.

### ▶️ Running the app

1. **Start the local Streamlit server:**
   ```bash
   streamlit run app.py
   ```
2. **Open** the local URL shown in your terminal (usually http://localhost:8501).
3. **Read the overview** in the sidebar to see what the assistant can do.
4. **Start chatting** in the input box at the bottom of the page. Try one of the example prompts:
   - `Describe the tools to which you have access.`
   - `Read Section 1 of the employee handbook and summarize it.`
   - `Look up Jane Doe's role at the company.`
   - `Write a new handbook section that says 'Hello, world!'`
5. **Check the tool callouts:** when the assistant uses a custom tool, its response shows which tool ran, the input it received, and the output it returned.

> 💡 **Tip:** The assistant runs at most one tool per message, so ask for one action at a time (for example, read a section first, then ask for your edits in a follow-up message).

## 🧰 Technologies

| Tool | Purpose |
|---|---|
| 🐍 **Python** | Core language |
| 🎈 **Streamlit** | Web UI, chat interface, and session state, all written in Python |
| 🤖 **OpenAI API** | `gpt-4o-mini` chat completions and tool (function) calling |
| 📁 **Text and JSON files** | Simple in-repo storage for handbook sections and the fictitious team directory |
| 🔐 **Streamlit Secrets** | Secure storage of the OpenAI API key |

## 🚧 Limitations/Shortcomings

While the purpose of this project is to create a simple proof-of-concept AI web application written entirely in Python, it is worth mentioning a few opportunities for optimization and improvement.

The handbook and directory data are fictitious and stored as plain files, so edits and deletions are permanent with no version history or undo. The assistant handles a single tool call per message, and contact lookup currently requires an exact (albeit case-insensitive) match on a directory entry's name or job title. 

Additionally, chat history and rate limiting live in the Streamlit session, so they reset when the page is refreshed. This means context/memory is not preserved and rate limiting enforcement can be circumvented, thus it is not a substitute for server-side enforcement.

In a production application, you would also need support for user signup/authentication, role-based permissions, audit logging, a proper database layer or CMS, and more granular error handling. A more robust front-end framework like React would be preferable.

## 📄 License

This project is licensed under the **Creative Commons Attribution-NonCommercial 4.0 International** license.

You can view the terms of that license here:
[https://creativecommons.org/licenses/by-nc/4.0/](https://creativecommons.org/licenses/by-nc/4.0/)

## 🙏 Acknowledgments

This project was inspired by the [Codecademy](https://codecademy.com) course _Augmented LLMs for AI Agents_. In that course, students are guided through the steps to build a basic first version of this application. Since forking from that, additional modifications and customizations were made to enhance code organization, modularity, functionality like rate limiting, and overall robustness.