import boto3
# import json
import requests
from datetime import datetime
# while True:
# inp = input("enter your prompt")
# if inp == "q":
#     break
model_id = "us.anthropic.claude-3-5-sonnet-20241022-v2:0"

client = boto3.client("bedrock-runtime",region_name="us-east-1")

# respomse_body = {
#     "anthropic_version": "bedrock-2023-05-31",
#     # "system": "you are a experienced person in computer science",
#     "messages": [
#         {
#             "role": "user",
#             "content": [{"type": "text","text": inp}]
#         }
#     ],
#     "max_tokens": 500,

# }

# response = client.invoke_model(
#     modelId=model_id,
#     body=json.dumps(respomse_body)
# )

# output = json.loads(response['body'].read())
# print(output["content"][0]["text"])

# def get_weather_data(location):
#     """Get real weather data using Open-Meteo API"""
#     try:
#         geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={location}"
#         geo_data = requests.get(geo_url).json()
        
#         if not geo_data.get('results'):
#             return "Location not found"
            
#         lat = geo_data['results'][0]['latitude']
#         lon = geo_data['results'][0]['longitude']
        
#         weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m"
#         weather_data = requests.get(weather_url).json()
        
#         temp = weather_data['current']['temperature_2m']
#         return f"Current temperature in {location}: {temp}°C"
        
#     except Exception as e:
#         return f"Weather API error: {str(e)}"

# weather_tool = {
#     "toolSpec": {
#         "name": "get_weather",
#         "description": "Get current weather temperature for any location worldwide",
#         "inputSchema": {
#             "json": {
#                 "type": "object",
#                 "properties": {
#                     "location": {
#                         "type": "string",
#                         "description": "City name, address, or location (e.g., 'New York', 'London', 'Tokyo')"
#                     }
#                 },
#                 "required": ["location"]
#             }
#         }
#     }
# }


# user_message = [{"text":"what is the current weather in chennai"}]

# content = [
#     {
#         "role": "user",
#         "content": user_message
#     }
# ]
# tool_config = {"tools": [weather_tool]}

# response = client.converse(
#     modelId = model_id,
#     messages=content,
#     toolConfig=tool_config

# )
# output = response["output"]["message"]["content"][0]["text"]
# print(output)



# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: Apache-2.0


import boto3
import requests
from botocore.exceptions import ClientError

# Create a Bedrock Runtime client in the AWS Region you want to use.
client = boto3.client("bedrock-runtime", region_name="us-east-1")

# Set the model ID - using Claude 3.5 Sonnet for tool calling
model_id = "us.anthropic.claude-3-5-sonnet-20241022-v2:0"

# def get_weather_data(location):
#     """Get real weather data using Open-Meteo API"""
#     try:
#         geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={location}"
#         geo_data = requests.get(geo_url).json()
        
#         if not geo_data.get('results'):
#             return "Location not found"
            
#         lat = geo_data['results'][0]['latitude']
#         lon = geo_data['results'][0]['longitude']
        
#         weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m"
#         weather_data = requests.get(weather_url).json()
        
#         temp = weather_data['current']['temperature_2m']
#         return f"Current temperature in {location}: {temp}°C"
        
#     except Exception as e:
#         return f"Weather API error: {str(e)}"

def get_weather_data(location: str):
    try:
        # Step 1: Geocoding - Convert location name to latitude and longitude
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={location}"
        geo_response = requests.get(geo_url)
        geo_response.raise_for_status() # Raise an HTTPError for bad responses (4xx or 5xx)
        geo_data = geo_response.json()
        
        if not geo_data.get('results'):
            return f"Location '{location}' not found. Please try a more specific name."
            
        lat = geo_data['results'][0]['latitude']
        lon = geo_data['results'][0]['longitude']
        # Get timezone from geocoding results if available, else use 'auto'
        timezone = geo_data['results'][0].get('timezone', 'auto') 

        # Step 2: Fetch Weather Forecast for 16 days
        weather_url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={lat}&longitude={lon}&"
            f"daily=temperature_2m_max,temperature_2m_min,precipitation_sum,weather_code&"
            f"timezone={timezone}&" # Use the obtained timezone
            f"forecast_days=16" # Explicitly request a 16-day forecast
        )
        weather_response = requests.get(weather_url)
        weather_response.raise_for_status() # Raise an HTTPError for bad responses (4xx or 5xx)
        weather_data = weather_response.json()
        
        # Step 3: Parse and Format the Forecast Data
        forecast_lines = []
        if 'daily' in weather_data:
            dates = weather_data['daily']['time']
            max_temps = weather_data['daily']['temperature_2m_max']
            min_temps = weather_data['daily']['temperature_2m_min']
            precipitations = weather_data['daily']['precipitation_sum']
            weather_codes = weather_data['daily']['weather_code']

            # Helper function to interpret WMO Weather codes (simplified)
            def interpret_weather_code(code):
                # Full list: https://www.nodc.noaa.gov/archive/arc0021/data/0.2/3.3/iso/wmo-code-tables/Vol_A/WMO%20485.pdf
                if code == 0: return "Clear Sky"
                if code in [1, 2, 3]: return "Mainly Clear to Overcast"
                if code in [45, 48]: return "Fog"
                if code in [51, 53, 55]: return "Drizzle"
                if code in [56, 57]: return "Freezing Drizzle"
                if code in [61, 63, 65]: return "Rain"
                if code in [66, 67]: return "Freezing Rain"
                if code in [71, 73, 75]: return "Snow"
                if code == 77: return "Snow Grains"
                if code in [80, 81, 82]: return "Rain Showers"
                if code in [85, 86]: return "Snow Showers"
                if code == 95: return "Thunderstorm"
                if code in [96, 99]: return "Thunderstorm with Hail"
                return "Unknown/Other"

            for i in range(len(dates)):
                date_obj = datetime.strptime(dates[i], '%Y-%m-%d').strftime('%A, %B %d')
                forecast_lines.append(
                    f"{date_obj}: "
                    f"Max {max_temps[i]}°C, Min {min_temps[i]}°C, "
                    f"Precipitation {precipitations[i]} mm, "
                    f"Conditions: {interpret_weather_code(weather_codes[i])}"
                )
            
            return "\n".join(forecast_lines)
        else:
            return "No daily forecast data available for this location."
        
    except requests.exceptions.RequestException as req_err:
        return f"Network or API request error: {req_err}"
    except KeyError as key_err:
        return f"Error parsing weather data (missing key): {key_err}. Response might be incomplete or malformed."
    except Exception as e:
        return f"An unexpected error occurred: {str(e)}"






# Define the weather tool specification
weather_tool = {
    "toolSpec": {
        "name": "get_weather",
        "description": "Get current weather temperature for any location worldwide",
        "inputSchema": {
            "json": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "City name, address, or location (e.g., 'New York', 'London', 'Tokyo')"
                    }
                },
                "required": ["location"]
            }
        }
    }
}

# Tool configuration
tool_config = {"tools": [weather_tool]}

def process_tool_call(user_message):
    """Process a conversation that may require tool calling"""
    
    # Start a conversation with the user message
    conversation = [
        {
            "role": "user",
            "content": [{"text": user_message}],
        }
    ]

    try:
        # Send the message to the model with tool configuration
        response = client.converse(
            modelId=model_id,
            messages=conversation,
            toolConfig=tool_config,
            inferenceConfig={"maxTokens": 1024, "temperature": 0.5}
        )

        # Check if the model wants to use a tool
        if response["stopReason"] == "tool_use":
            print("Model is requesting to use a tool...")
            
            # Add the model's response to conversation
            assistant_message = response["output"]["message"]
            conversation.append(assistant_message)
            
            # Process each tool use request
            tool_results = []
            for content in assistant_message["content"]:
                if "toolUse" in content:
                    tool_use = content["toolUse"]
                    tool_name = tool_use["name"]
                    tool_input = tool_use["input"]
                    
                    print(f"Executing tool: {tool_name} with input: {tool_input}")
                    
                    # Execute the tool
                    if tool_name == "get_weather":
                        location = tool_input["location"]
                        result = get_weather_data(location)
                        
                        # Format tool result
                        tool_results.append({
                            "toolResult": {
                                "toolUseId": tool_use["toolUseId"],
                                "content": [{"text": result}]
                            }
                        })
            
            # Send tool results back to the model
            if tool_results:
                conversation.append({
                    "role": "user",
                    "content": tool_results
                })
                
                # Get final response from model
                final_response = client.converse(
                    modelId=model_id,
                    messages=conversation,
                    toolConfig=tool_config,
                    inferenceConfig={"maxTokens": 1024, "temperature": 0.5}
                )
                
                # Extract and return final response
                response_text = final_response["output"]["message"]["content"][0]["text"]
                return response_text
        
        else:
            # No tool use needed, return direct response
            response_text = response["output"]["message"]["content"][0]["text"]
            return response_text

    except (ClientError, Exception) as e:
        return f"ERROR: Can't invoke '{model_id}'. Reason: {e}"


# Interactive mode
print("Interactive Mode (type 'quit' to exit):")
while True:
    user_input = input("\nYour query: ")
    if user_input.lower() in ['quit', 'exit', 'q']:
        break
        
    result = process_tool_call(user_input)
    print("\nResponse:")
    print(result)


