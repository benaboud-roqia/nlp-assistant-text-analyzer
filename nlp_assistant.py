import nltk
import string
import numpy as np
from nltk.corpus import stopwords, wordnet
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')

lemmatizer = WordNetLemmatizer()

# --------------------------
# 1. Preprocessing
# --------------------------
def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = ''.join([c for c in text if not c.isdigit()])
    words = word_tokenize(text)
    stop_words = stopwords.words('english')
    words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words]
    return " ".join(words)

# --------------------------
# 2. Résumé extractif
# --------------------------
def summarize(text, k=2):
    sentences = sent_tokenize(text)
    if k > len(sentences):
        k = len(sentences)
    cleaned = [preprocess(s) for s in sentences]
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(cleaned)
    scores = np.sum(X.toarray(), axis=1)
    top_indices = sorted(np.argsort(scores)[-k:])
    return " ".join([sentences[i] for i in top_indices])

# --------------------------
# 3. Extraction mots-clés
# --------------------------
def extract_keywords(text, n=5):
    text_clean = preprocess(text)
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform([text_clean])
    scores = zip(vectorizer.get_feature_names_out(), X.toarray()[0])
    sorted_words = sorted(scores, key=lambda x: x[1], reverse=True)
    return [word for word, score in sorted_words[:n]]

# --------------------------
# 4. Reformulateur (WordNet)
# --------------------------
def get_wordnet_pos(treebank_tag):
    if treebank_tag.startswith('J'):
        return wordnet.ADJ
    elif treebank_tag.startswith('V'):
        return wordnet.VERB
    elif treebank_tag.startswith('N'):
        return wordnet.NOUN
    return None

def reformulate(sentence):
    words = word_tokenize(sentence)
    tagged = pos_tag(words)
    result = []
    for word, tag in tagged:
        wn_pos = get_wordnet_pos(tag)
        replaced = False
        if wn_pos:
            synsets = wordnet.synsets(word, pos=wn_pos)
            for syn in synsets:
                for lemma in syn.lemmas():
                    synonym = lemma.name().replace('_', ' ')
                    if synonym.lower() != word.lower():
                        result.append(synonym)
                        replaced = True
                        break
                if replaced:
                    break
        if not replaced:
            result.append(word)
    return " ".join(result)

# --------------------------
# 5. Comparateur de similarité
# --------------------------
def similarity(text1, text2):
    texts = [preprocess(text1), preprocess(text2)]
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(texts)
    sim = cosine_similarity(X[0:1], X[1:2])
    return round(float(sim[0][0]), 4)

# --------------------------
# Chargement depuis fichier
# --------------------------
def load_text(source):
    try:
        with open(source, 'r', encoding='utf-8') as f:
            return f.read()
    except (FileNotFoundError, OSError):
        return source

# --------------------------
# TEST
# --------------------------
if __name__ == "__main__":
    text = """Artificial intelligence is transforming the world.
It is used in healthcare, education, and many industries.
AI helps automate tasks and improve decision making."""

    print("=== Résumé ===")
    print(summarize(text, 2))

    print("\n=== Mots-clés ===")
    print(extract_keywords(text, 5))

    print("\n=== Reformulation ===")
    print(reformulate("AI helps automate tasks and improve decision making."))

    print("\n=== Similarité ===")
    print(similarity(text, "AI is used in many industries"))
