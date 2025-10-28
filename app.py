from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
import os

# Load environment variables
load_dotenv()

# Get the OpenAI API key from .env
api_key = os.getenv("OPENAI_API_KEY")

# Flask App Init
app = Flask(__name__)

# Error if key missing
if not api_key:
    raise ValueError("❌ OPENAI_API_KEY not found in .env file")

# Initialize LangChain Model
llm = ChatOpenAI(model="gpt-4o-mini", max_tokens=150, temperature=0.7)

# Store for chat histories (session-based)
store = {}

def get_chat_history(session_id: str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

# Chat prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])

# Build chain with memory
chain = prompt | llm

chain_with_history = RunnableWithMessageHistory(
    chain,
    get_chat_history,
    input_messages_key="input",
    history_messages_key="history"
)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_input = request.json.get("message")
        session_id = request.json.get("session_id", "default_user")

        # Call the LangChain pipeline
        response = chain_with_history.invoke(
            {"input": user_input},
            config={"configurable": {"session_id": session_id}}
        )

        return jsonify({
            "response": response.content,
            "status": "success"
        })

    except Exception as e:
        return jsonify({
            "response": f"Error: {str(e)}",
            "status": "error"
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
