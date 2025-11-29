import pandas as pd
import re
from collections import Counter

def extract_themes():
    print("Loading sentiment data...")
    df = pd.read_csv('ALL_reviews_with_sentiment.csv')
    
    # Define theme keywords
    themes = {
        'Login Issues': ['login', 'password', 'sign in', 'authentication', 'access'],
        'Transaction Problems': ['transfer', 'transaction', 'payment', 'money', 'send'],
        'App Performance': ['slow', 'crash', 'freeze', 'lag', 'loading'],
        'User Interface': ['interface', 'ui', 'design', 'layout', 'navigation'],
        'Customer Support': ['support', 'help', 'service', 'response', 'contact'],
        'Security Concerns': ['security', 'safe', 'hack', 'privacy', 'secure'],
        'Feature Requests': ['feature', 'should have', 'add', 'missing', 'want']
    }
    
    print("Analyzing themes in reviews...")
    
    # Analyze themes for each bank
    for bank in df['bank'].unique():
        print(f"\n=== {bank} BANK ===")
        bank_reviews = df[df['bank'] == bank]
        
        print(f"Total reviews: {len(bank_reviews)}")
        print(f"Positive: {len(bank_reviews[bank_reviews['sentiment_label'] == 'POSITIVE'])}")
        print(f"Negative: {len(bank_reviews[bank_reviews['sentiment_label'] == 'NEGATIVE'])}")
        
        # Analyze negative reviews for pain points
        negative_reviews = bank_reviews[bank_reviews['sentiment_label'] == 'NEGATIVE']
        
        print("\nTop themes in NEGATIVE reviews:")
        theme_counts = {}
        
        for theme, keywords in themes.items():
            count = 0
            for review in negative_reviews['review']:
                review_lower = str(review).lower()
                if any(keyword in review_lower for keyword in keywords):
                    count += 1
            theme_counts[theme] = count
        
        # Show top 5 themes
        for theme, count in sorted(theme_counts.items(), key=lambda x: x[1], reverse=True)[:5]:
            if count > 0:
                print(f"  {theme}: {count} reviews")
    
    # Save thematic analysis results
    thematic_results = []
    
    for idx, row in df.iterrows():
        review_themes = []
        review_text = str(row['review']).lower()
        
        for theme, keywords in themes.items():
            if any(keyword in review_text for keyword in keywords):
                review_themes.append(theme)
        
        thematic_results.append({
            'review_id': idx,
            'review_text': row['review'],
            'bank': row['bank'],
            'rating': row['rating'],
            'sentiment_label': row['sentiment_label'],
            'themes': ', '.join(review_themes) if review_themes else 'General Feedback'
        })
    
    thematic_df = pd.DataFrame(thematic_results)
    thematic_df.to_csv('reviews_with_themes.csv', index=False)
    
    print(f"\nThematic analysis complete!")
    print(f"Themes saved to 'reviews_with_themes.csv'")
    
    return thematic_df

if __name__ == "__main__":
    extract_themes()
