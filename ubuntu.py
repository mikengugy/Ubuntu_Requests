import os
import requests
from urllib.parse import urlparse

def fetch_image():
    print("🌍 The Wisdom of Ubuntu: 'I am because we are' 🌍")
    url = input("Please enter the URL of the image you want to fetch: ").strip()

    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename: 
            filename = "downloaded_image.jpg"

        filepath = os.path.join(folder, filename)

       
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully saved to: {filepath}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL. Please make sure it starts with http:// or https://")
    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out. Try again later.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
