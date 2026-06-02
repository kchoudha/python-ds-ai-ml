"""
Natural Language Processing (NLP)
Text processing, analysis, and machine learning on text.

Key Concepts:
- Text preprocessing (tokenization, lowercasing, stemming)
- Text representation (Bag of Words, TF-IDF, Word2Vec)
- Sentiment analysis
- Named Entity Recognition
- Topic modeling
"""

import re
from collections import Counter


def demonstrate_text_preprocessing():
    """
    Demonstrates text preprocessing techniques.
    
    Use Case: Preparing text data for machine learning models
    """
    print("=" * 70)
    print("NATURAL LANGUAGE PROCESSING: Text Preprocessing")
    print("=" * 70)
    
    text = "Natural Language Processing (NLP) is fascinating! It's amazing!"
    
    print(f"\nOriginal text: '{text}'")
    
    # 1. Lowercasing
    print("\n1. LOWERCASING")
    lowered = text.lower()
    print(f"   Result: '{lowered}'")
    
    # 2. Removing punctuation
    print("\n2. REMOVING PUNCTUATION")
    cleaned = re.sub(r'[^\w\s]', '', text.lower())
    print(f"   Result: '{cleaned}'")
    
    # 3. Tokenization
    print("\n3. TOKENIZATION (Splitting into words)")
    tokens = cleaned.split()
    print(f"   Tokens: {tokens}")
    
    # 4. Removing stop words
    print("\n4. REMOVING STOP WORDS")
    stop_words = {'is', 'it', 'the', 'a', 'and'}
    filtered = [token for token in tokens if token not in stop_words]
    print(f"   Stop words: {stop_words}")
    print(f"   Filtered: {filtered}")
    
    # 5. Word frequency
    print("\n5. WORD FREQUENCY ANALYSIS")
    freq = Counter(filtered)
    print(f"   Word frequencies: {freq.most_common(3)}")
    
    print("\n" + "=" * 70)


def demonstrate_sentiment_analysis():
    """
    Demonstrates sentiment analysis concepts.
    
    Use Case: Analyzing emotions in customer reviews, social media posts
    """
    print("\n" + "=" * 70)
    print("NATURAL LANGUAGE PROCESSING: Sentiment Analysis")
    print("=" * 70)
    
    print("\n1. SENTIMENT ANALYSIS APPROACHES")
    print("\n   a) Lexicon-Based (Using sentiment dictionaries)")
    print("      Code Example:")
    print("      from textblob import TextBlob")
    print("      text = 'This product is amazing!'")
    print("      blob = TextBlob(text)")
    print("      polarity = blob.sentiment.polarity  # Range: -1 to 1")
    print("      - Negative: polarity < -0.1")
    print("      - Neutral: -0.1 <= polarity <= 0.1")
    print("      - Positive: polarity > 0.1")
    
    print("\n   b) Machine Learning-Based")
    print("      Code Example:")
    print("      from sklearn.feature_extraction.text import TfidfVectorizer")
    print("      from sklearn.ensemble import RandomForestClassifier")
    print("      vectorizer = TfidfVectorizer()")
    print("      X_train = vectorizer.fit_transform(train_texts)")
    print("      classifier = RandomForestClassifier()")
    print("      classifier.fit(X_train, train_labels)")
    
    print("\n   c) Deep Learning-Based (Neural Networks)")
    print("      Code Example:")
    print("      model = keras.Sequential([")
    print("          keras.layers.Embedding(vocab_size, 100),")
    print("          keras.layers.LSTM(128),")
    print("          keras.layers.Dense(32, activation='relu'),")
    print("          keras.layers.Dense(1, activation='sigmoid')")
    print("      ])")
    
    print("\n2. EXAMPLE ANALYSIS")
    texts = [
        "I love this product! Excellent quality!",
        "Terrible experience. Very disappointed.",
        "It's okay, nothing special."
    ]
    print("\n   Sample Sentiments:")
    for i, text in enumerate(texts, 1):
        print(f"   {i}. '{text}'")
    print("   Predictions would be: Positive, Negative, Neutral")
    
    print("\n3. NAMED ENTITY RECOGNITION (NER)")
    print("   Identifying and classifying named entities (person, place, organization)")
    print("\n   Code Example:")
    print("   import spacy")
    print("   nlp = spacy.load('en_core_web_sm')")
    print("   text = 'Apple Inc. is located in Cupertino, California'")
    print("   doc = nlp(text)")
    print("   for ent in doc.ents:")
    print("       print(ent.text, ent.label_)")
    print("\n   Output:")
    print("   Apple Inc. ORG")
    print("   Cupertino GPE")
    print("   California GPE")
    
    print("\n" + "=" * 70)


def demonstrate_word_embeddings():
    """
    Demonstrates word embedding concepts.
    
    Use Case: Converting words to numerical vectors for ML
    """
    print("\n" + "=" * 70)
    print("WORD EMBEDDINGS")
    print("=" * 70)
    
    print("\n1. WORD2VEC")
    print("   Converts words to numerical vectors capturing semantic meaning")
    print("   Code Example:")
    print("   from gensim.models import Word2Vec")
    print("   sentences = [['python', 'is', 'great'],")
    print("                ['machine', 'learning', 'is', 'powerful']]")
    print("   model = Word2Vec(sentences, vector_size=100, window=5, min_count=1)")
    print("   vector = model.wv['python']  # Get vector for 'python'")
    print("   similarity = model.wv.similarity('python', 'java')")
    
    print("\n2. GLOVE (Global Vectors for Word Representation)")
    print("   Pre-trained embeddings capturing global word statistics")
    
    print("\n3. FASTTEXT")
    print("   Handles out-of-vocabulary words using subword information")
    
    print("\n4. CONTEXTUAL EMBEDDINGS (Transformers)")
    print("   Code Example:")
    print("   from transformers import AutoTokenizer, AutoModel")
    print("   tokenizer = AutoTokenizer.from_pretrained('bert-base-uncased')")
    print("   model = AutoModel.from_pretrained('bert-base-uncased')")
    print("   inputs = tokenizer('Hello world', return_tensors='pt')")
    print("   outputs = model(**inputs)")
    print("   embeddings = outputs.last_hidden_state")
    
    print("\n" + "=" * 70)


if __name__ == "__main__":
    demonstrate_text_preprocessing()
    demonstrate_sentiment_analysis()
    demonstrate_word_embeddings()
