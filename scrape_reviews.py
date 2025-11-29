from google_play_scraper import reviews_all
import pandas as pd
import time

def scrape_bank_reviews():
    # Updated with correct app IDs from our search
    apps = {
        'CBE': 'com.combanketh.mobilebanking',
        'BOA': 'com.boa.BoaMobileBanking', 
        'DASHEN': 'com.dashen.dashensuperapp'
    }
    
    all_reviews = []
    
    for bank_name, app_id in apps.items():
        print(f"Scraping reviews for {bank_name}...")
        
        try:
            # Get reviews from Google Play Store - try Ethiopia region
            reviews = reviews_all(
                app_id,
                lang='en',
                country='et',  # Changed to Ethiopia
                sleep_milliseconds=1000
            )
            
            # Convert to DataFrame
            df = pd.DataFrame(reviews)
            df['bank'] = bank_name
            df['source'] = 'Google Play'
            
            all_reviews.append(df)
            print(f"Successfully scraped {len(df)} reviews for {bank_name}")
            
        except Exception as e:
            print(f"Error scraping {bank_name}: {e}")
            # Create empty dataframe to avoid breaking the script
            empty_df = pd.DataFrame(columns=['content', 'score', 'at', 'bank', 'source'])
            all_reviews.append(empty_df)
        
        # Wait between requests to be polite
        time.sleep(2)
    
    # Combine all reviews
    if all_reviews:
        final_df = pd.concat(all_reviews, ignore_index=True)
        print(f"Total reviews collected: {len(final_df)}")
        
        # Save raw data
        final_df.to_csv('raw_reviews.csv', index=False)
        print("Raw reviews saved to 'raw_reviews.csv'")
        
        return final_df
    else:
        print("No reviews were collected!")
        return pd.DataFrame()

if __name__ == "__main__":
    scrape_bank_reviews()
