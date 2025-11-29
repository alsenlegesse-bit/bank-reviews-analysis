import pandas as pd
from transformers import pipeline

def analyze_sentiment():
    print("Loading data...")
    df = pd.read_csv('cleaned_reviews.csv')
    print(f"Analyzing sentiment for {len(df)} reviews...")
    
    # Initialize sentiment analysis
    print("Loading sentiment model...")
    classifier = pipeline("sentiment-analysis")
    
    # Analyze first 100 reviews to test (then we can do all)
    sample_size = 100
    sample_df = df.head(sample_size).copy()
    
    print(f"Analyzing first {sample_size} reviews...")
    
    sentiments = []
    scores = []
    
    for review in sample_df['review']:
        try:
            result = classifier(str(review))[0]
            sentiments.append(result['label'])
            scores.append(result['score'])
        except:
            sentiments.append('NEUTRAL')
            scores.append(0.5)
    
    sample_df['sentiment_label'] = sentiments
    sample_df['sentiment_score'] = scores
    
    # Save results
    output_file = 'reviews_with_sentiment.csv'
    sample_df.to_csv(output_file, index=False)
    
    print(f"Sentiment analysis complete!")
    print(f"Results saved to {output_file}")
    print(f"Sentiment distribution:")
    print(sample_df['sentiment_label'].value_counts())
    
    return sample_df

if __name__ == "__main__":
    analyze_sentiment()
