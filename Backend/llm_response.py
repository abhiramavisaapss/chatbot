import re


# ============================================
# CLEAN RESPONSE FUNCTION
# ============================================

def clean_response(text):

    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ============================================
# GENERATE RESPONSE
# ============================================

def generate_response(user_query, retrieved_chunks):

    # ----------------------------------------
    # NO RESULTS
    # ----------------------------------------

    if not retrieved_chunks:

        return (
            "Sorry, I couldn't find that information."
        )


    # ----------------------------------------
    # BEST CHUNK
    # ----------------------------------------

    best_chunk = retrieved_chunks[0]

    chunk_text = best_chunk["chunk_text"]


    # ----------------------------------------
    # QUERY LOWERCASE
    # ----------------------------------------

    query = user_query.lower()


    # ========================================
    # CONTACT QUERIES
    # ========================================

    if any(word in query for word in [
        "contact",
        "phone",
        "email",
        "instagram",
        "insta",
        "support"
    ]):


        # ------------------------------------
        # EXTRACT EMAIL
        # ------------------------------------

        email = re.findall(
            r'[\w\.-]+@[\w\.-]+',
            chunk_text
        )


        # ------------------------------------
        # EXTRACT PHONE
        # ------------------------------------

        phone = re.findall(
            r'\+91\s?\d+',
            chunk_text
        )


        # ------------------------------------
        # EXTRACT INSTAGRAM
        # ------------------------------------

        insta = re.findall(
            r'@\w+\.?\w*',
            chunk_text
        )


        response_parts = []


        if insta:

            response_parts.append(
                f"Instagram: {insta[0]}"
            )


        if email:

            response_parts.append(
                f"Email: {email[0]}"
            )


        if phone:

            response_parts.append(
                f"Phone: {phone[0]}"
            )


        return " | ".join(response_parts)


    # ========================================
    # PRICE QUERIES
    # ========================================

    elif any(word in query for word in [
        "price",
        "ticket",
        "cost",
        "fee",
        "amount"
    ]):

        sentences = chunk_text.split(".")


        for sentence in sentences:

            if "₹" in sentence:

                return clean_response(sentence)


    # ========================================
    # LOCATION QUERIES
    # ========================================

    elif any(word in query for word in [
        "location",
        "venue",
        "where"
    ]):

        sentences = chunk_text.split(".")

        return clean_response(sentences[0])


    # ========================================
    # DEFAULT SHORT RESPONSE
    # ========================================

    sentences = chunk_text.split(".")


    short_response = ".".join(
        sentences[:2]
    )


    return clean_response(short_response)