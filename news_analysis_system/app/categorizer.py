def categorize_news(text):

    text = text.lower()

    if any(word in text for word in
           ["ai", "chatgpt", "python", "software", "technology"]):
        return "Technology"

    elif any(word in text for word in
             ["stock", "market", "finance", "bank"]):
        return "Finance"

    elif any(word in text for word in
             ["cricket", "football", "sports", "nba"]):
        return "Sports"

    elif any(word in text for word in
             ["government", "election", "president"]):
        return "Politics"

    return "General"