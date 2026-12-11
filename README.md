# Python LLM CLI Chatbot

A simple command-line chatbot built with Python that supports multiple LLM providers. Users can interact with the chatbot through the terminal and choose between a Mock provider and Google Gemini.

The project demonstrates provider selection, API integration, conversation history, input validation, error handling, streaming concepts, and automated testing.

## 1. Project Overview

The chatbot allows users to:

- Chat through an interactive command-line interface.
- Select an LLM provider.
- Run in Mock mode without an API key.
- Connect to Google Gemini using an API key.
- Maintain a limited conversation history.
- Validate user input.
- Handle provider errors such as invalid API keys, rate limits, and temporary service unavailability.
- Exit the chatbot safely.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Gemini API | Real AI-generated responses |
| Google Gen AI SDK | Gemini integration |
| OpenAI SDK | Optional OpenAI provider |
| python-dotenv | Load environment variables |
| unittest | Automated testing |
| VS Code | Development environment |


### 3. File descriptions

| File | Description |
|---|---|
| `main.py` | Starts and manages the chatbot |
| `providers.py` | Contains Mock, Gemini, and OpenAI provider classes |
| `conversation.py` | Manages conversation history |
| `errors.py` | Defines and classifies errors |
| `usage.py` | Estimates token usage and example costs |
| `streaming.py` | Demonstrates asynchronous streaming |
| `tool_dispatch.py` | Demonstrates tool selection and dispatch |
| `reporting.py` | Records execution results |
| `tests/test_app.py` | Contains automated tests |
| `.env` | Stores private API configuration |
| `.env.example` | Provides an environment-variable template |
| `evaluation.csv` | Stores test evaluation results |
| `run_report.csv` | Stores execution reports |

## 4. Installation and Setup

### Step 1: Install Python

Install Python 3.10 or newer and verify the installation:

```bash
python --version
```

### Step 2: Open the project

Open the `llm_cli_project` folder in Visual Studio Code.

Open the integrated terminal:

**Terminal → New Terminal**

### Step 3: Install dependencies

Run:

```bash
python -m pip install -r requirements.txt
```

The requirements file should contain:

```text
python-dotenv
google-genai
openai
```

### Step 4: Configure environment variables

Create a file named `.env` in the project root.

Add:

```env
GEMINI_API_KEY=your_actual_gemini_api_key
GEMINI_MODEL=gemini-3.8-flash
```

Replace the placeholder with your actual Gemini API key.

Get a Gemini API key from:

https://aistudio.google.com/app/apikey

**Security:** Never upload `.env` or expose your API key in screenshots, source code, or GitHub.

## 5. Running the Chatbot

### Run in Mock mode

Mock mode does not require an API key or an internet connection.

```bash
python main.py --provider mock
```

### Run in Gemini mode

```bash
python main.py --provider gemini
```

### Run in OpenAI mode

```bash
python main.py --provider openai
```

OpenAI mode requires a valid OpenAI API key and a supported model configured in your provider settings.

## 6. Example Chatbot Interaction

Example output in Mock mode:

```text
Chatbot started!
Provider: mock
Type 'exit' to quit.

You: Hello
Bot: Mock response: Hello

You: What is Python?
Bot: Mock response: What is Python?

You: exit
Goodbye!
```

Example output in Gemini mode:

```text
Chatbot started!
Provider: gemini
Type 'exit' to quit.

You: Hi
Bot: Hello! How can I help you today?

You: Explain artificial intelligence.
Bot: Artificial intelligence is the ability
of computer systems to perform tasks that
normally require human intelligence.

You: exit
Goodbye!
```

*Actual Gemini responses will vary.*

## 7. Conversation Management

The project uses a Python list or deque to maintain conversation history.

The history is limited to the most recent five turns.

This helps prevent unlimited history growth.

Separate conversation instances maintain independent histories.

## 8. Input Validation

The chatbot validates user input before sending it to the provider.

Examples of validation:

- Empty messages are rejected.
- Messages exceeding the configured size limit are rejected.
- Unknown provider names are rejected.
- Valid messages are processed normally.

The example project uses a 4,000-character input limit.

## 9. Error Handling

The chatbot handles common API errors.

| Error | Meaning | Expected handling |
|---|---|---|
| 401 | Invalid or unauthorized API key | Check API credentials |
| 429 | Rate limit exceeded | Wait before retrying |
| 503 | Provider temporarily unavailable | Retry with backoff |
| General error | Other provider failure | Display an error message |

Temporary service errors may be retried using exponential backoff.

For example, retry delays can be 2 seconds and 4 seconds.

## 10. Streaming and Tool Dispatch

The project includes separate modules demonstrating:

- Asynchronous response streaming in chunks.
- Handling stream interruption.
- Dispatching valid tools through an allowlist.
- Rejecting unknown tool names.

These modules can be tested independently of the basic chatbot interaction.

## 11. Automated Testing

Run the test suite using:

```bash
python -m unittest discover -s tests -v
```

The tests cover:

- Normal user input.
- Empty input.
- Oversized input.
- Unknown providers.
- Independent conversations.
- Conversation history limits.
- Missing API keys.
- Provider errors.
- Error classification.
- Streaming behavior.
- Stream interruption.
- Valid and invalid tool dispatch.

A successful test run should end with:

```text
Ran 13 tests

OK
```

The exact number of tests depends on the current test file.

## 12. Usage and Cost Estimation

The project includes a basic token and cost estimation demonstration.

Any sample token prices used in the project are hypothetical educational values, not live provider prices.

Actual API costs depend on the selected provider, model, usage, and current pricing.

## 13. Evaluation and Execution Reports

The project uses two CSV files:

**evaluation.csv**

Stores test cases and their observed results.

**run_report.csv**

Stores execution information such as:

- Timestamp.
- Execution mode.
- Response latency.
- Result status.

The report should not contain API keys or private user prompts.

Only record results that have actually been observed.

## 14. Security Considerations

- Store API keys in `.env`.
- Never hardcode API keys in Python files.
- Add `.env` to `.gitignore`.
- Do not commit private credentials to GitHub.
- Use environment variables to configure providers.
- Avoid recording private prompts in execution logs.

## 15. Future Improvements

Possible future enhancements include:

- Support for additional LLM providers.
- Better streaming integration.
- Persistent conversation storage.
- Improved retry and timeout handling.
- More comprehensive automated tests.
- A graphical user interface.
- More detailed usage analytics.

## 16. Conclusion

This project demonstrates how to build a provider-selectable Python CLI chatbot using an LLM architecture.

It supports offline Mock testing and real Google Gemini API integration.

It also demonstrates conversation management, input validation, error handling, streaming concepts, tool dispatch, and automated testing.

The project provides a foundation for learning how to build and extend LLM-powered applications using Python.
