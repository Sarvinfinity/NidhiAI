import re

def parse_intent(text):
    text = text.lower()

    result = {
        "intent": None,
        "amount": None,
        "date": None
    }

    # Amount extraction
    amount_match = re.search(r'\d+', text)
    if amount_match:
        result["amount"] = int(amount_match.group())

    # Date detection
    if "இன்று" in text or "iniku" in text:
        result["date"] = "today"
    elif "நேற்று" in text or "netru" in text:
        result["date"] = "yesterday"
    elif "நாளைக்கு" in text or "naalaiku" in text:
        result["date"] = "tomorrow"

    # Intent detection
    if "செலவு" in text or "selavu" in text:
        result["intent"] = "expense"
    elif "வரவு" in text or "varavu" in text:
        result["intent"] = "income"
    elif "கடன்" in text or "kadan" in text:
        if "கொடுத்தேன்" in text or "kuduthen" in text:
            result["intent"] = "loan_repayment"
        else:
            result["intent"] = "loan_taken"
    elif "மீதம்" in text or "balance" in text:
        result["intent"] = "balance_query"

    return result