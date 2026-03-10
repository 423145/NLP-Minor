import spacy

nlp = spacy.load("en_core_web_sm")

# abbreviation expansion
abbreviations = {

    "ml": "machine learning",
    "dl": "deep learning",
    "ai": "artificial intelligence",
    "nlp": "natural language processing",
    "cv": "computer vision",

    "js": "javascript",

    "fe": "frontend",
    "be": "backend",

    "api": "api",

    "k8s": "kubernetes"
}


def normalize_text(text):

    text = text.lower()

    # handle special characters
    text = text.replace("c++", "cplusplus")
    text = text.replace("c#", "csharp")
    text = text.replace(".net", "dotnet")

    # normalize formats
    text = text.replace("node.js", "nodejs")
    text = text.replace("react.js", "react")
    text = text.replace("express.js", "expressjs")

    return text


def preprocess_text(text):

    text = normalize_text(text)

    doc = nlp(text)

    tokens = []

    for token in doc:

        if token.is_stop or token.is_punct:
            continue

        word = token.lemma_.lower()

        # expand abbreviations
        if word in abbreviations:
            tokens.extend(abbreviations[word].split())
        else:
            tokens.append(word)

    return tokens