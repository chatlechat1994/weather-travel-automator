import requests

def check_weather_and_suggest(city):
    """Fetches weather, suggests an activity, and logs the result."""
    url = f"https://wttr.in/{city}?format=j1"
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            temp = int(data['current_condition'][0]['temp_C'])
            
            
            if temp > 20:
                advice = "SUNNY"
                msg = "Suggest outdoor walking tour and sunblock!"
            elif 10 < temp <= 20:
                advice = "CHILLY"
                msg = "Suggest a light jacket and a museum visit."
            else:
                advice = "COLD"
                msg = "Suggest hot chocolate and indoor activities."
            
         
            report_line = f"{city}: {temp}C - {advice}"
            print(f"--- {city} ---")
            print(f"Advice: {msg} [{advice}]")


            with open("weather_log.txt", "a") as f:
                f.write(report_line + "\n")
            
            return advice
            
        else:
            print(f"Error: API returned status {response.status_code} for {city}")
            return "ERROR"
            
    except Exception as e:
        print(f"An error occurred with {city}: {e}")
        return "ERROR"

def run_batch_report(cities):
    """Manages the process for multiple cities."""
    print("========================================")
    print("   CITY HEALTH & TRAVEL MONITOR         ")
    print("========================================\n")
    
    # Add a timestamp or header to the log file for this run
    with open("weather_log.txt", "a") as f:
        f.write("\n--- NEW REPORT SESSION ---\n")
        
    for city in cities:
        check_weather_and_suggest(city)
        print("-" * 40)


if __name__ == "__main__":
    my_cities = ["Porto", "Paris", "London"]
    run_batch_report(my_cities)