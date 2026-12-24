import re
from collections import Counter

POSITIVE = {
    "good", "great", "benefit", "benefits", "improve", "improves", "effective",
    "fair", "positive", "support", "supports", "important", "opportunity",
    "opportunities", "progress", "success", "better", "protect", "help", "helps"
}
NEGATIVE = {
    "bad", "harm", "harms", "harmful", "risk", "risks", "worse", "fail",
    "failure", "negative", "unfair", "danger", "dangerous", "problem",
    "problems", "oppose", "opposes", "ineffective", "damage", "damages"
}
SUPPORT_CUES = ["i support", "i agree", "should", "must", "in favor", "benefits", "we need"]
OPPOSE_CUES = ["i oppose", "i disagree", "should not", "must not", "against", "cannot support"]
ARGUMENT_CUES = ["because", "therefore", "thus", "since", "consequently", "this means", "as a result"]
EVIDENCE_CUES = ["for example", "for instance", "according to", "research shows", "data shows", "evidence", "study found"]
STOPWORDS = {
    "the","and","for","that","this","with","from","have","has","are","was","were",
    "you","your","they","their","them","then","than","into","about","would","could",
    "should","will","what","when","where","which","while","there","here","because",
    "been","being","also","only","more","most","some","such","very","can","not",
    "but","our","out","its","it's","who","how","why","all","any","each","may"
}

def count_phrases(text, phrases):
    lower = text.lower()
    return sum(lower.count(phrase) for phrase in phrases)

def analyze_text(text: str):
    tokens = re.findall(r"[a-zA-Z']+", text.lower())
    if len(tokens) < 5:
        raise ValueError("Please enter at least five words for a useful analysis.")

    positive = sum(token in POSITIVE for token in tokens)
    negative = sum(token in NEGATIVE for token in tokens)
    if positive > negative:
        sentiment = "Positive"
    elif negative > positive:
        sentiment = "Negative"
    else:
        sentiment = "Neutral / mixed"

    support = count_phrases(text, SUPPORT_CUES)
    oppose = count_phrases(text, OPPOSE_CUES)
    if support > oppose:
        stance = "Support-oriented cues"
    elif oppose > support:
        stance = "Opposition-oriented cues"
    else:
        stance = "Unclear or mixed cues"

    argument_count = count_phrases(text, ARGUMENT_CUES)
    evidence_count = count_phrases(text, EVIDENCE_CUES)
    terms = [t for t in tokens if len(t) > 3 and t not in STOPWORDS]
    frequent = [{"term": word, "count": count} for word, count in Counter(terms).most_common(8)]

    return {
        "sentiment": sentiment,
        "stance": stance,
        "word_count": len(tokens),
        "positive_cues": positive,
        "negative_cues": negative,
        "argument_cues": argument_count,
        "evidence_cues": evidence_count,
        "frequent_terms": frequent,
        "method": "lexical_heuristic_baseline",
        "limitations": "Exploratory cues only; this baseline does not understand context, sarcasm, factual accuracy, or speaker intent."
    }
