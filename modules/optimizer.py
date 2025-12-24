def optimize(words, priority_words=None, max_size=None):
    """
    words: full generated wordlist
    priority_words: list of important words to force at top
    max_size: limit final wordlist size
    """

    if priority_words is None:
        priority_words = []

    # Remove duplicates
    words = list(dict.fromkeys(words))

    # Remove very weak words (length < 4)
    words = [w for w in words if len(w) >= 4]

    # Remove priority words from main list to avoid duplicates
    priority_set = set(priority_words)
    words = [w for w in words if w not in priority_set]

    # Simple likelihood scoring
    def score(word):
        s = 0
        if any(c.isdigit() for c in word):
            s += 2
        if any(c in "!@#$" for c in word):
            s += 2
        if word.lower() != word:
            s += 1
        if len(word) >= 8:
            s += 1
        return s

    # Sort by score (descending)
    words.sort(key=score, reverse=True)

    # Combine priority + optimized list
    final = priority_words + words

    # Apply size limit
    if max_size:
        final = final[:max_size]

    return final
