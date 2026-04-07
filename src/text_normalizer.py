def normalize_text(text):
    mapping = {
        "iniku": "iniki",
        "inniku": "iniki",
        "selavu": "selavu",
        "paninen": "paninen",
        "panninen": "paninen",
        "varavu": "varavu",
        "vandhuchu": "vandhuchu",
        "netru": "netru",
        "naalaiku": "naalaiku",
        "kadan": "kadan",
        "vanginen": "vanginen",
        "kuduthen": "kuduthen",
        "balance": "balance",
        "evlo": "evlo",
        "iruku": "iruku"
    }

    words = text.lower().split()
    normalized_words = []

    for word in words:
        normalized_words.append(mapping.get(word, word))

    return " ".join(normalized_words)