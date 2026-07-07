from flask import Flask, render_template, request
import os
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Create AI Agent
agent = Agent(
    model=Groq(
        id="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
    ),
    markdown=True,
)

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        query = request.form.get("query")

        if query:

            response = agent.run(
                f"""
You are an expert AI Research Assistant.

Research the following topic in detail:

{query}

Give the answer using the following format:

# Introduction

# History

# Key Concepts

# Advantages

# Disadvantages

# Applications

# Future Scope

# Conclusion
"""
            )

            result = response.content

    return render_template(
        "index.html",
        result=result
    )


if __name__ == "__main__":
    app.run(debug=True)