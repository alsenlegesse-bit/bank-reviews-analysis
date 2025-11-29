from google_play_scraper import search
import pandas as pd

# Search for Ethiopian banking apps
search_terms = [
    "Commercial Bank of Ethiopia",
    "Bank of Abyssinia", 
    "Dashen Bank",
    "CBE mobile banking",
    "Abyssinia mobile bank",
    "Dashen mobile"
]

for term in search_terms:
    print(f"\nSearching for: '{term}'")
    try:
        results = search(term, lang='en', country='et')  # Try Ethiopia country
        for result in results:
            print(f"  App: {result['title']}")
            print(f"  ID: {result['appId']}")
            print(f"  Score: {result.get('score', 'N/A')}")
            print("  ---")
    except Exception as e:
        print(f"  Error: {e}")
