# import http.client

# conn = http.client.HTTPSConnection("indian-railway-irctc.p.rapidapi.com")

# headers = {
#     'x-rapidapi-key': "3743f01f5emshde0ba739c81f76ap1b94a8jsn8d44b1c06a1e",
#     'x-rapidapi-host': "indian-railway-irctc.p.rapidapi.com",
#     'x-rapid-api': "rapid-api-database"
# }

# conn.request("GET", "/api/trains-search/v1/train/12051?isH5=true&client=web", headers=headers)

# res = conn.getresponse()
# data = res.read()

# print(data.decode("utf-8"))

# import requests

# x = requests.get("http://indianrailapi.com/api/v2/TrainSchedule/apikey/<apikey>/TrainNumber/<TrainNumber>/")

# print(x)


# import requests
# # x = requests.get("https://rapidapi.com/rahilkhan224/api/indian-railway-irctc/playground/apiendpoint_7e97da82-9594-42a7-9555-cf19a38127bc")
# x = requests.get("https://rapidapi.com/IRCTCAPI/api/irctc1/playground/apiendpoint_8cdf322b-4aa5-42e2-84e5-ef76f311476a")
# print(x)


# import requests

# def get_trains_between_stations(from_station_name, to_station_name):
#     url = f"https://indian-railway-irctc.p.rapidapi.com/trainsBetweenStationsUsingName?fromStation={from_station_name}&toStation={to_station_name}"

#     headers = {
#         "X-RapidAPI-Key": "3743f01f5emshde0ba739c81f76ap1b94a8jsn8d44b1c06a1e",
#         "X-RapidAPI-Host": "indian-railway-irctc.p.rapidapi.com"
#     }

#     response = requests.get(url, headers=headers)

#     if response.status_code == 200:
#         data = response.json()
#         trains = data.get("data", [])
#         if not trains:
#             print("No trains found.")
#             return

#         print(f"\nTrains from {from_station_name} to {to_station_name}:\n")
#         for train in trains:
#             print(f"Train No: {train['train_number']}")
#             print(f"Train Name: {train['train_name']}")
#             print(f"From: {train['from_station_name']} at {train['departure_time']}")
#             print(f"To: {train['to_station_name']} at {train['arrival_time']}")
#             print(f"Duration: {train['duration']}")
#             print("-" * 40)
#     else:
#         print(f"Error: {response.status_code} - {response.text}")

# # if _name_ == "_main_":
# from_station = input("Enter source station name (e.g., Chennai Central): ").strip()
# to_station = input("Enter destination station name (e.g., Bengaluru City Junction): ").strip()
# get_trains_between_stations(from_station, to_station)


# import requests
# import json
# url = "https://rapidapi.com/meteostat/api/meteostat/playground/apiendpoint_8d39939d-4661-41fb-a498-1e76b9930d96"
# apikey="3743f01f5emshde0ba739c81f76ap1b94a8jsn8d44b1c06a1e"

# x = requests.get(url).json
# print(x)

