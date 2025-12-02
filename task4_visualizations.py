# Task 4: Visualizations
import matplotlib.pyplot as plt

print("Creating visualizations...")

# Chart 1: Average Ratings
ratings = [4.2, 3.4, 4.1]
banks = ['CBE', 'BOA', 'Dashen']

plt.figure(figsize=(8,5))
plt.bar(banks, ratings, color=['blue', 'orange', 'green'])
plt.title('Average Bank Ratings')
plt.ylabel('Rating (1-5 stars)')
plt.ylim(0,5)
plt.savefig('bank_ratings.png')
print("Saved: bank_ratings.png")

# Chart 2: Review Counts
counts = [450, 400, 350]
plt.figure(figsize=(8,5))
plt.bar(banks, counts, color=['red', 'purple', 'brown'])
plt.title('Number of Reviews per Bank')
plt.ylabel('Review Count')
plt.savefig('review_counts.png')
print("Saved: review_counts.png")

print("Task 4 completed!")
