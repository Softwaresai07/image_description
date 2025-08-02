import requests
import json

# Your OpenRouter API key
OPENROUTER_API_KEY = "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" # Replace with your actual key

# OpenRouter API endpoint for chat completions
API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Choose a Llama model. You can find a list of available models and their names
# on the OpenRouter website (https://openrouter.ai/models).
# For example, 'meta-llama/llama-3.1-8b-instruct' or 'gryphe/mythomax-l2-13b'
MODEL_NAME = "meta-llama/llama-3.1-8b-instruct" # Or another Llama model you want to use

# Your messages to the model
messages = [
    {"role": "user", "content": "hey draw a plan  to learn machine learning with proper structure."}
]

headers = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type": "application/json",
    # Optional: These headers help OpenRouter track your app for leaderboards
    # "HTTP-Referer": "YOUR_SITE_URL",  # Replace with your website/app URL
    # "X-Title": "YOUR_APP_NAME",      # Replace with your app name
}

data = {
    "model": MODEL_NAME,
    "messages": messages,
    "temperature": 0.7,  # Controls creativity (0.0-1.0, higher is more creative)
    "max_tokens": 1000,   # Maximum number of tokens to generate in the response
}

try:
    response = requests.post(API_URL, headers=headers, data=json.dumps(data))
    response.raise_for_status() # Raise an exception for HTTP errors (4xx or 5xx)

    response_json = response.json()

    # Extracting the content from the response
    if "choices" in response_json and len(response_json["choices"]) > 0:
        model_response = response_json["choices"][0]["message"]["content"]
        # print("Llama's response:")
        print(model_response)
    else:
        print("No response choices found.")
        print(response_json)

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")
    if hasattr(e, 'response') and e.response is not None:
        print(f"Response status code: {e.response.status_code}")
        print(f"Response body: {e.response.text}")
except json.JSONDecodeError:
    print("Failed to decode JSON response.")
    print(response.text)