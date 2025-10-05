rimport webbrowser
import time
import subprocess
import datetime
import sys

BASE_URL = "http://127.0.0.1:5000/news"

# ✅ Allowed regions and categories
VALID_REGIONS = ["india", "world", "china", "russia"]
VALID_CATEGORIES = ["sports", "health", "entertainment", "crime"]

# Dictionary of supported browsers and their default paths
SUPPORTED_BROWSERS = {
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "edge": r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
}

def open_news(url, browser_path):
    print(f"📖 Opening: {url}")
    try:
        subprocess.Popen([browser_path, url])
    except FileNotFoundError:
        print(f"❌ Error: The browser at path '{browser_path}' was not found. Please check the path and try again.")
        print("Using default browser instead.")
        webbrowser.open(url)


def choose_region():
    """Ask user for a valid region"""
    while True:
        print("\n🌍 Choose a region:")
        for i, r in enumerate(VALID_REGIONS, 1):
            print(f"{i}. {r.title()}")

        choice = input("Enter number or name: ").strip().lower()

        # If entered a number
        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= len(VALID_REGIONS):
                return VALID_REGIONS[choice - 1]

        # If entered text
        if choice in VALID_REGIONS:
            return choice

        print("❌ Invalid region. Try again!")

def choose_category():
    """Ask user for a valid category"""
    while True:
        print("\n📰 Choose a category:")
        for i, c in enumerate(VALID_CATEGORIES, 1):
            print(f"{i}. {c.title()}")

        choice = input("Enter number or name: ").strip().lower()

        # If entered a number
        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= len(VALID_CATEGORIES):
                return VALID_CATEGORIES[choice - 1]

        # If entered text
        if choice in VALID_CATEGORIES:
            return choice

        print("❌ Invalid category. Try again!")

def choose_browser():
    """Ask user for a browser from the supported list"""
    while True:
        print("\n🌐 Choose a browser to open the news:")
        for browser in SUPPORTED_BROWSERS:
            print(f" - {browser.title()}")
        
        choice = input("Enter browser name: ").strip().lower()
        if choice in SUPPORTED_BROWSERS:
            return SUPPORTED_BROWSERS[choice]
        print("❌ Invalid browser. Please choose from the list.")


def main():
    # Display the new heading with a design
    print("\n" + "="*40)
    print("✨ THE DAILY NEWS COMPILE ✨")
    print("="*40)
    
    # Get and format the current date and time
    now = datetime.datetime.now()
    formatted_date_time = now.strftime("%A, %B %d, %Y | %I:%M %p").upper()
    print(f"**{formatted_date_time}**")
    print("-" * 40)
    
    # Prompt user for name and DOB
    name = input("\nPlease enter your name: ").strip()
    
   

    browser_path = choose_browser()

    while True:
        region = choose_region()
        category = choose_category()
        
        # Build URL. The 'state' handling has been removed as it is no longer a valid option.
        url = f"{BASE_URL}/{category}/{region}"

        print(f"\n🌐 Opening: {url}\n")
        time.sleep(1)  # small pause for effect
        open_news(url, browser_path)

        again = input("Do you want to search again? (y/n): ").strip().lower()
        if again != "y":
            print("👋 Exiting News Browser Helper. Bye!")
            break

if __name__ == "__main__":
    main()
