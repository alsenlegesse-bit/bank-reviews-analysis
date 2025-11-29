import pandas as pd
import numpy as np

def preprocess_reviews():
    try:
        df = pd.read_csv('raw_reviews.csv')
        print(f"Initial number of reviews: {len(df)}")
        
        initial_count = len(df)
        df = df.drop_duplicates(subset=['content'], keep='first')
        print(f"Removed {initial_count - len(df)} duplicate reviews")
        
        df = df.dropna(subset=['content'])
        if 'score' in df.columns:
            df['score'] = df['score'].fillna(0)
        
        if 'at' in df.columns:
            df['date'] = pd.to_datetime(df['at'], errors='coerce').dt.strftime('%Y-%m-%d')
            df = df.dropna(subset=['date'])
        else:
            df['date'] = pd.Timestamp.now().strftime('%Y-%m-%d')
        
        final_columns = {
            'content': 'review',
            'score': 'rating', 
            'date': 'date',
            'bank': 'bank',
            'source': 'source'
        }
        available_columns = [col for col in final_columns.keys() if col in df.columns]
        processed_df = df[available_columns].rename(columns=final_columns)
        
        processed_df['review'] = processed_df['review'].astype(str).str.strip()
        processed_df = processed_df[processed_df['review'].str.len() > 0]
        
        print(f"Final cleaned reviews: {len(processed_df)}")
        print("\nReviews per bank:")
        print(processed_df['bank'].value_counts())
        
        processed_df.to_csv('cleaned_reviews.csv', index=False)
        print("Cleaned reviews saved to 'cleaned_reviews.csv'")
        
        return processed_df
        
    except FileNotFoundError:
        print("Error: raw_reviews.csv not found. Please run scrape_reviews.py first.")
        return pd.DataFrame()
    except Exception as e:
        print(f"Error during preprocessing: {e}")
        return pd.DataFrame()

if __name__ == "__main__":
    preprocess_reviews()
