# Simple Weather Data Agent

An AI-powered weather agent that uses [Hugging Face Inference API](https://huggingface.co/docs/huggingface_hub/guides/inference) with the **Kimi-K2-Thinking** model to answer weather-related questions via tool calling.

## How It Works

1. The user asks a weather question (e.g. *"What is the temperature in Delhi?"*).
2. The LLM decides whether to invoke the `get_temperature` tool.
3. If a tool call is made, the agent executes it locally using dummy temperature data, feeds the result back to the model, and returns the final natural-language answer.

### Project Structure

```
src/
├── app.py          # Agent orchestration – builds tool definitions, manages the
│                   #   multi-turn chat loop, and drives the conversation.
└── dummy_tool.py   # Dummy temperature tool – Pydantic models, JSON schema, and
                    #   hardcoded temperature data for Delhi, Mumbai & Kolkata.
```

### Key Components

| Component | File | Description |
|---|---|---|
| `run_weather_agent()` | `src/app.py` | Entry point that sends the user question to the model and handles tool-call round-trips. |
| `build_temperature_tool()` | `src/app.py` | Constructs the tool definition (JSON schema) passed to the chat API. |
| `get_temperature()` | `src/dummy_tool.py` | Returns hardcoded temperature strings for supported cities. |
| `TemperatureRequest` / `TemperatureResponse` | `src/dummy_tool.py` | Pydantic models for request validation and structured responses. |

## Prerequisites

- Python 3.10+
- A [Hugging Face](https://huggingface.co/) account and API token

## Setup

1. **Clone the repository**

   ```bash
   git clone <repo-url>
   cd simple-weather-data-agent
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set your Hugging Face token**

   ```bash
   # Linux / macOS
   export HF_TOKEN="hf_..."

   # Windows PowerShell
   $env:HF_TOKEN = "hf_..."
   ```

## Usage

```bash
python src/app.py
```

You will be prompted to enter a weather question. Press **Enter** to use the default (*"What is the temperature in Delhi?"*).

### Supported Cities (dummy data)

| City | Temperature |
|---|---|
| Delhi | 30 °C |
| Mumbai | 28 °C |
| Kolkata | 32 °C |

Any other city will return *"Temperature data not available for this city."*

## Example

```
Ask a weather question [What is the temperature in Delhi?]: What is the temperature in Mumbai?

Answer: The current temperature in Mumbai is 28 degrees Celsius.
```
