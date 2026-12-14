# 🧠 Chain of Thought – Multi-Step AI Problem Solver

A Python-based AI application powered by **Google Gemini 2.5 Flash** that breaks down user queries into smaller steps and processes them through a structured, sequential workflow.

The project explores how LLMs can handle complex queries using structured prompts, JSON responses, and conversation history.

## 📌 What is Chain of Thought (CoT)?

**Chain of Thought (CoT)** is a prompting technique that encourages a Large Language Model (LLM) to approach a problem through intermediate steps rather than directly generating a final answer.

Instead of jumping straight to the result, the model follows a structured approach:

1. Understand the problem.
2. Identify the approach.
3. Work through the solution.
4. Check the result.
5. Provide the final answer.

This approach can help make problem-solving outputs more structured and easier to follow.

> Note: This project implements a structured, multi-step response workflow. It does not expose or retrieve a model's private internal reasoning.

## 🚀 Project Overview

This project uses the Gemini API to create a multi-step AI problem solver.

When a user submits a query, the application asks Gemini to generate responses in a predefined sequence. Each response is converted into a Python dictionary and stored in conversation history.

The next API request receives the previous conversation, allowing the model to continue from the previous step.

### Workflow

The application follows five stages:

| Step     | Description                                            |
| -------- | ------------------------------------------------------ |
| Analyze  | Understand and identify the user's query.              |
| Think    | Identify an appropriate approach to solve the problem. |
| Output   | Generate the solution.                                 |
| Validate | Check whether the generated solution is correct.       |
| Result   | Present the final response with an explanation.        |

## ⚙️ Tech Stack

- **Python** – Core programming language.
- **Google Gemini 2.5 Flash** – Large Language Model.
- **Google Gen AI SDK** – Communication with the Gemini API.
- **python-dotenv** – Environment variable management.
- **JSON** – Structured model responses and conversation data.

## 🏗️ How It Works

The application follows a sequential interaction process:

1. **User Input:** Accepts a query through the terminal.
2. **System Prompt:** Provides Gemini with instructions about the problem-solving workflow.
3. **API Request:** Sends the user query and system instructions to Gemini.
4. **JSON Parsing:** Converts the model's JSON response into a Python dictionary using `json.loads()`.
5. **Conversation History:** Stores the model response in the `messages` list.
6. **Continuation:** Sends a continuation message to request the next step.
7. **Loop Control:** Continues processing until the configured stopping condition is reached.

### Architecture

```text
             User Input
                 |
                 v
          System Instructions
                 |
                 v
          Google Gemini API
                 |
                 v
           JSON Response
                 |
                 v
          Parse JSON Response
                 |
                 v
        Store in Message History
                 |
                 v
          Check Current Step
                 |
           +-----+-----+
           |           |
        Continue     Output
           |           |
           v           v
       Next API     Print Result
        Request         |
           |            v
           +------>  End
```

## 📂 Project Structure

```text
Gen-AI/
│
├── .venv/              # Virtual environment
├── .env                # API key (not committed)
├── .gitignore
├── requirements.txt
└── chat_2.py           # Main application
```

## 🛠️ Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>
```

```bash
cd Gen-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Alternatively:

```bash
pip install google-genai python-dotenv
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

### 5. Run the Application

```bash
python chat_2.py
```

Enter your query in the terminal and let Gemini process it through the configured workflow.

## 💡 Example

**Input:**

```text
Give me the multiplication table of 10.
```

**Expected workflow:**

```text
Analyze:
The user is asking for a multiplication table of 10.

Think:
The task requires generating multiples of 10.

Output:
10 x 1 = 10
10 x 2 = 20
10 x 3 = 30
...

Validate:
Check that each multiple is calculated correctly.

Result:
Here is the multiplication table of 10.
```

_The actual response wording and formatting are generated by Gemini._

## 🔑 Key Concepts Learned

Through this project, the following concepts are explored:

- Prompt Engineering
- Chain of Thought Prompting
- Large Language Models (LLMs)
- Google Gemini API Integration
- Structured JSON Output
- JSON Serialization and Deserialization
- Python Lists and Dictionaries
- Conversation History Management
- Loops and Conditional Logic
- Multi-Step AI Workflows

## 🔮 Future Improvements

- Implement complete execution of all five workflow stages.
- Add interactive multi-turn conversations.
- Introduce Pydantic for structured response validation.
- Explore Gemini function calling and tool integration.
- Experiment with autonomous AI agent workflows.

## 👨‍💻 Author

**Kushal Kumar**

Computer Science Engineering Student | Exploring Generative AI, LLMs and AI Agent Development.

- GitHub: [kushalkumar-creator](https://github.com/kushalkumar-creator)

---

⭐ If you find this project useful, consider giving it a star!
