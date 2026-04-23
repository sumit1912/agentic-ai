import json
import os

from huggingface_hub import InferenceClient

from dummy_tool import TemperatureRequest, get_temperature, temperature_request_schema

MODEL_NAME = "moonshotai/Kimi-K2-Thinking"
DEFAULT_QUESTION = "What is the temperature in Delhi?"


def create_client() -> InferenceClient:
    hf_token = os.getenv("HF_TOKEN")
    if not hf_token:
        raise ValueError("Set HF_TOKEN in your environment before running this script.")

    return InferenceClient(api_key=hf_token, model=MODEL_NAME)


def build_temperature_tool() -> dict:
    return {
        "type": "function",
        "function": {
            "name": "get_temperature",
            "description": "Return temperature information for a city.",
            "parameters": temperature_request_schema(),
        },
    }


def run_temperature_tool(tool_call) -> dict:
    arguments = json.loads(tool_call.function.arguments or "{}")
    payload = TemperatureRequest(**arguments)
    tool_result = get_temperature(payload.city)
    return {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "name": "get_temperature",
        "content": tool_result,
    }


def ask_question(client: InferenceClient, question: str):
    return client.chat.completions.create(
        messages=[{"role": "user", "content": question}],
        tools=[build_temperature_tool()],
        tool_choice="auto",
    )


def continue_after_tool_call(client: InferenceClient, question: str, assistant_message) -> str:
    messages = [{"role": "user", "content": question}]
    messages.append(
        {
            "role": "assistant",
            "content": assistant_message.content or "",
            "tool_calls": [
                {
                    "id": tool_call.id,
                    "type": "function",
                    "function": {
                        "name": tool_call.function.name,
                        "arguments": tool_call.function.arguments,
                    },
                }
                for tool_call in assistant_message.tool_calls
            ],
        }
    )

    for tool_call in assistant_message.tool_calls:
        if tool_call.function.name == "get_temperature":
            messages.append(run_temperature_tool(tool_call))

    final_response = client.chat.completions.create(
        messages=messages,
        tools=[build_temperature_tool()],
        tool_choice="auto",
    )
    return final_response.choices[0].message.content or "No response returned."


def run_weather_agent(question: str) -> str:
    client = create_client()
    response = ask_question(client, question)
    assistant_message = response.choices[0].message

    if getattr(assistant_message, "tool_calls", None):
        return continue_after_tool_call(client, question, assistant_message)

    return assistant_message.content or "No response returned."


def prompt_for_question() -> str:
    user_input = input(f"Ask a weather question [{DEFAULT_QUESTION}]: ").strip()
    return user_input or DEFAULT_QUESTION


def main() -> None:
    question = prompt_for_question()
    answer = run_weather_agent(question)
    print(f"\nAnswer: {answer}")


if __name__ == "__main__":
    main()

