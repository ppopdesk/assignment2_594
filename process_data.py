import pandas as pd
import random
from sklearn.model_selection import train_test_split

# Set random seed for reproducibility
random.seed(42)

# Load the data
df = pd.read_excel('AIGTxt.xlsx')

# Filter to CS domain
allowed_domains = [
    'Computer Science and Artificial Intelligence',
    'Natural Language Processing',
    'Mathematics and Statistics'
]
df = df[df['Domain'].isin(allowed_domains)]

# Remove Mixed Text column
df = df.drop(columns=['Mixed Text'])

# Randomly sample 1000 rows (or all if less)
sample_size = min(1000, len(df))
df = df.sample(n=sample_size, random_state=42)

# Create new dataset
texts = []
labels = []

for _, row in df.iterrows():
    if random.choice([0, 1]) == 1:  # Heads: ChatGPT, label=1
        texts.append(row['ChatGPT-Generated'])
        labels.append(1)
    else:  # Tails: Human, label=0
        texts.append(row['Human-Generated'])
        labels.append(0)

# New dataframe
clean_df = pd.DataFrame({'text': texts, 'label': labels})

# Stratified split: 800 train, 200 test
train_df, test_df = train_test_split(clean_df, test_size=0.2, stratify=clean_df['label'], random_state=42)

# Save to CSV
train_df.to_csv('train.csv', index=False)
test_df.to_csv('test.csv', index=False)

print("Processing complete. Train and test datasets saved.")