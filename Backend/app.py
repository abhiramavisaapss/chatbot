from flask import Flask
from flask import request
from flask import jsonify
from flask_cors import CORS

from retrieval import retrieve_chunks

from llm_response import generate_response


# ============================================
# CREATE FLASK APP
# ============================================

app = Flask(__name__)


CORS(app)

# ============================================
# CHAT API
# ============================================

@app.route("/chat", methods=["POST"])

def chat():

    # ----------------------------------------
    # GET USER MESSAGE
    # ----------------------------------------

    data = request.json

    user_query = data.get("message")


    # ----------------------------------------
    # RETRIEVE RELEVANT CHUNKS
    # ----------------------------------------

    retrieved_chunks = retrieve_chunks(
        user_query
    )


    # ----------------------------------------
    # GENERATE AI RESPONSE
    # ----------------------------------------

    answer = generate_response(
        user_query,
        retrieved_chunks
    )


    # ----------------------------------------
    # RETURN RESPONSE
    # ----------------------------------------

    return jsonify({
        "response": answer
    })


# ============================================
# RUN SERVER
# ============================================

if __name__ == "__main__":

    app.run(
        debug=True
    )