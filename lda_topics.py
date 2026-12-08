"""
LDA Topic Modeling for Audience Narrative Discovery
Author: Ryan J. Gautreaux (ORCID 0000-0002-2804-4668)
Adapted from topic-modeling teaching code by Dr. Dror Walter (Georgia State University).
Affiliation: Georgia State University
Input: a CSV of posts (see README). License: MIT.
Usage: python lda_topics.py posts.csv [--text-column text] [--topics 4]
Purpose: Identify emergent audience discourse themes via Latent Dirichlet Allocation.
"""

# --- Libraries ---
import argparse
import pandas as pd
import re
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation

# --------------------------------------------------------------------
# 1. Load & Preprocess Data
# --------------------------------------------------------------------
parser = argparse.ArgumentParser(description="LDA topic model for audience discourse themes.")
parser.add_argument("input", help="CSV file of posts")
parser.add_argument("--text-column", help="name of the text column (default: text, else the first column)")
parser.add_argument("--topics", type=int, default=4, help="number of topics (default: 4, as in the chapter)")
args = parser.parse_args()

df = pd.read_csv(args.input)

# Detect text column (adjust if needed)
text_col = args.text_column or ("text" if "text" in df.columns else df.columns[0])

def clean_text(text):
    """Normalize text for LDA."""
    if pd.isna(text):
        return ""
    text = re.sub(r"http\S+", "", text)       # remove URLs
    text = re.sub(r"[^A-Za-z\s]", "", text)   # remove punctuation
    text = text.lower().strip()
    return text

df["clean_text"] = df[text_col].apply(clean_text)

# --------------------------------------------------------------------
# 2. Topic Modeling (LDA)
# --------------------------------------------------------------------
# Vectorize text (bag-of-words)
vectorizer = CountVectorizer(max_df=0.8, min_df=5, stop_words="english")
X = vectorizer.fit_transform(df["clean_text"])

# Fit LDA model
lda = LatentDirichletAllocation(n_components=args.topics, random_state=42)
lda.fit(X)

# Extract top terms per topic
terms = vectorizer.get_feature_names_out()
topic_terms = {
    f"Topic {i+1}": [terms[j] for j in topic.argsort()[-10:]]
    for i, topic in enumerate(lda.components_)
}

# Print results
print("\n=== TOPIC MODEL (Audience Narratives) ===")
for topic, words in topic_terms.items():
    print(f"{topic}: {', '.join(words)}")

