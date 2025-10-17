'''
    Welcome to Elite 101 this program is a starter for your chatbot project.
    The starter prompts the user to enter their name and then greets them with a personalized message.

    Functions:
        get_user_name(): Prompts the user to enter their name and returns it.
        greet_user(name): Prints a greeting message using the provided name.
        main(): Main function that orchestrates the user input and greeting process.

    Execution:
        When the script is run directly (not imported as a module), it will execute the main() function.


    def get_location():
        return input("Please enter your location: ")


    def get_user_name():
        return input("Please enter your name: ")

    def greet_user(name):
        print(f"Hello, {name}, how are you?")

    def main():
        user_name = get_user_name()
        greet_user(user_name)

    if __name__ == "__main__":
        main()
'''

import requests # pip install requests, an external library for making HTTP requests

def ip_to_location(ip: str) -> dict: # function expects a string and returns a dictionary
    '''
    Converts a valid IP address to latitude, longitude, city, and country
    Uses the ipapi.co API to fetch location data
    '''
    try:
        url = f"https://ipwho.is/{ip}" # Construct the API URL
        response = requests.get(url, timeout=10) # Make a GET request to the API with a timeout of 10 seconds
        response.raise_for_status() # Raise an error in case of bad responses
        data = response.json() # Parse the JSON response

        return {
            "latitude": data.get("latitude"),
            "longitude": data.get("longitude"),
            "city": data.get("city"),
            "country": data.get("country"),
            "zip_code": data.get("postal")
        }

    except Exception as e:
        return {"Error": str(e)}

def geolocation_api(lat, long, keywords=["school", "university", "college"], radius_mi=15):
    pass


if __name__ == "__main__":
    print(geolocation_api(40.7128, -74.0060)) # Example coordinates for New York City
    '''
    # user_ip = requests.get("https://api.ipify.org").text
    This doesn't work if you're running this using Github Codespaces or any other cloud IDE
    because the IP address returned will be that of the cloud IDE, not your local computer.
    If you want to test this, download the code and run it locally on your computer.
    Therefore, we simply will prompt the user to enter their IP address manually.
    '''
    user_ip = input("Please enter your IP address (nothing will be stored): ")
    print(ip_to_location(user_ip))
