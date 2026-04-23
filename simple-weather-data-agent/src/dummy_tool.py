from pydantic import BaseModel, Field


class TemperatureRequest(BaseModel):
    city: str = Field(..., description="City name to fetch temperature for")


class TemperatureResponse(BaseModel):
    city: str
    temperature: str


def temperature_request_schema() -> dict:
    return {
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": "City name to fetch temperature for",
            }
        },
        "required": ["city"],
        "additionalProperties": False,
    }


def get_temperature(city: str) -> str:
    if city.lower() == "delhi":
        return "30 degrees Celsius"
    elif city.lower() == "mumbai":
        return "28 degrees Celsius"
    elif city.lower() == "kolkata":
        return "32 degrees Celsius"
    else:
        return "Temperature data not available for this city."


def get_temperature_with_schema(payload: TemperatureRequest) -> TemperatureResponse:
    return TemperatureResponse(city=payload.city, temperature=get_temperature(payload.city))


if __name__ == "__main__":
    print("Input schema:")
    print(temperature_request_schema())
    print("\nOutput schema:")
    print(TemperatureResponse.model_json_schema())
    print("\nExample usage:")
    print(get_temperature_with_schema(TemperatureRequest(city="Delhi")))