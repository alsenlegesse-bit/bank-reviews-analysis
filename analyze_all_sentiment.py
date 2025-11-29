import pandas as pd
from transformers import pipeline
import time

def analyze_all_sentiment():
    print("Loading all reviews...")
    df = pd.read_csv('cleaned_reviews.csv')
    print(f"Analyzing ALL {len(df)} reviews...")
    
    classifier = pipeline("sentiment-analysis")
    
    all_sentiments = []
    all_scores = []
    
    # Process in smaller batches to avoid timeouts
    batch_size = 50
    
    for i in range(0, len(df), batch_size):
        end_idx = min(i + batch_size, len(df))
        batch = df.iloc[i:end_idx]
        
        print(f"Processing reviews {i+1}-{end_idx}...")
        
        batch_sentiments = []
        batch_scores = []
        
        for review in batch['review']:
            try:
                result = classifier(str(review))[0]
                batch_sentiments.append(result['label'])
                batch_scores.append(result['score'])
            except Exception as e:
                print(f"Error on review {i}: {e}")
                batch_sentiments.append('NEUTRAL')
                batch_scores.append(0.5)
        
        all_sentiments.extend(batch_sentiments)
        all_scores.extend(batch_scores)
        
        # Small delay between batches
        time.sleep(1)
    
    df['sentiment_label'] = all_sentiments
    df['sentiment_score'] = all_scores
    
    output_file = 'ALL_reviews_with_sentiment.csv'
    df.to_csv(output_file, index=False)
    
    print(f"\nCOMPLETE! Analyzed all {len(df)} reviews!")
    print(f"Saved to {output_file}")
    print(f"\nFinal sentiment distribution:")
    print(df['sentiment_label'].value_counts())
    print(f"\nSentiment by bank:")
    print(df.groupby('bank')['sentiment_label'].value_counts())
    
    return df

if __name__ == "__main__":
    analyze_all_sentiment()
