from flask import Flask, redirect, request, session
from azure.identity import InteractiveBrowserCredential
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Entra ID config
TENANT_ID = "your-tenant-id"
CLIENT_ID = "your-client-id"

@app.route("/")
def home():
    if "token" not in session:
        return redirect("/login")
    return "✅ Authenticated! You can now chat with the AI."

@app.route("/login")
def login():
    credential = InteractiveBrowserCredential(
        tenant_id=TENANT_ID,
        client_id=CLIENT_ID
    )
    token = credential.get_token("https://graph.microsoft.com/.default")
    session["token"] = token.token
    return redirect("/")

@app.route("/chat")
def chat():
    if "token" not in session:
        return redirect("/login")
    # Your AI chatbot logic here
    return "🤖 AI chatbot response..."

if __name__ == "__main__":
    app.run(debug=True)