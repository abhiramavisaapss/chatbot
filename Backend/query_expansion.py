# ============================================
# query_expansion.py
# JamNights Chatbot - Query Expansion Module
# ============================================

import re


# =========================================================
# CUSTOM SYNONYM DICTIONARY
# =========================================================

SYNONYMS = {

    # -----------------------------------------------------
    # Ticket & Pricing
    # -----------------------------------------------------
    "ticket": [
        "entry fee",
        "ticket price",
        "ticket cost",
        "pass amount",
        "pricing",
        "ticket amount",
        "entry amount",
        "ticket charges"
    ],

    "price": [
        "cost",
        "amount",
        "fee",
        "pricing",
        "ticket price",
        "entry fee"
    ],

    # -----------------------------------------------------
    # Refund & Cancellation
    # -----------------------------------------------------
    "refund": [
        "cancel ticket",
        "money back",
        "refund policy",
        "cancellation",
        "ticket cancellation",
        "refund available"
    ],

    "cancel": [
        "refund",
        "cancellation",
        "money back",
        "cancel booking"
    ],

    # -----------------------------------------------------
    # Venue & Location
    # -----------------------------------------------------
    "venue": [
        "location",
        "place",
        "event location",
        "where is the event",
        "address"
    ],

    "location": [
        "venue",
        "place",
        "address",
        "where"
    ],

    # -----------------------------------------------------
    # Parking
    # -----------------------------------------------------
    "parking": [
        "bike parking",
        "car parking",
        "parking facility",
        "vehicle parking"
    ],

    # -----------------------------------------------------
    # Singing & Participation
    # -----------------------------------------------------
    "sing": [
        "perform",
        "sing on stage",
        "participate",
        "open mic",
        "audience singing"
    ],

    "stage": [
        "perform",
        "participate",
        "sing on stage"
    ],

    # -----------------------------------------------------
    # DSLR / Camera
    # -----------------------------------------------------
    "camera": [
        "dslr",
        "photography",
        "photos",
        "videography"
    ],

    "dslr": [
        "camera",
        "photography",
        "photo taking"
    ],

    # -----------------------------------------------------
    # Couples
    # -----------------------------------------------------
    "couples": [
        "partner",
        "boyfriend",
        "girlfriend",
        "date",
        "relationship"
    ],

    # -----------------------------------------------------
    # Age Restriction
    # -----------------------------------------------------
    "age": [
        "age restriction",
        "kids allowed",
        "children allowed",
        "minimum age"
    ],

    # -----------------------------------------------------
    # Payments
    # -----------------------------------------------------
    "payment": [
        "upi",
        "google pay",
        "phonepe",
        "paytm",
        "transaction"
    ],

    # -----------------------------------------------------
    # Timing
    # -----------------------------------------------------
    "time": [
        "timing",
        "schedule",
        "event time",
        "starts at"
    ],

    # -----------------------------------------------------
    # Event
    # -----------------------------------------------------
    "event": [
        "jamnights session",
        "music event",
        "musical night",
        "jamming session"
    ]
}


# =========================================================
# TEXT CLEANING FUNCTION
# =========================================================

def clean_text(text):
    """
    Clean and normalize user query
    """

    text = text.lower()

    # Remove special characters
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


# =========================================================
# QUERY EXPANSION FUNCTION
# =========================================================

def expand_query(user_query):
    """
    Expands user query using synonym dictionary
    """

    # Step 1: Clean query
    cleaned_query = clean_text(user_query)

    # Step 2: Start with original query
    expanded_terms = [cleaned_query]

    # Step 3: Check synonym mappings
    for keyword, synonyms in SYNONYMS.items():

        # If keyword found in query
        if keyword in cleaned_query:

            expanded_terms.extend(synonyms)

    # Step 4: Remove duplicates
    expanded_terms = list(set(expanded_terms))

    # Step 5: Combine into expanded query
    expanded_query = " ".join(expanded_terms)

    return expanded_query


# =========================================================
# OPTIONAL INTENT DETECTION
# =========================================================

def detect_intent(user_query):

    query = clean_text(user_query)

    intents = {

        "ticket_query": [
            "ticket",
            "price",
            "entry fee",
            "cost"
        ],

        "refund_query": [
            "refund",
            "cancel",
            "money back"
        ],

        "venue_query": [
            "venue",
            "location",
            "where"
        ],

        "parking_query": [
            "parking"
        ],

        "participation_query": [
            "sing",
            "stage",
            "perform"
        ]
    }

    for intent, keywords in intents.items():

        for keyword in keywords:

            if keyword in query:
                return intent

    return "general_query"


# =========================================================
# MAIN TESTING
# =========================================================

if __name__ == "__main__":

    print("\n========== JamNights Query Expansion ==========\n")

    while True:

        user_query = input("Ask Question: ")

        if user_query.lower() == "exit":
            break

        expanded = expand_query(user_query)

        intent = detect_intent(user_query)

        print("\nExpanded Query:")
        print(expanded)

        print("\nDetected Intent:")
        print(intent)

        print("\n---------------------------------------------\n")