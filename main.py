from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import asyncio

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

# Simple in-memory conversation store
conversation_history = []

# Knowledge Base
portfolio_data = {
    "about": "Chirag Sharma is a 4th-year B.Tech student in Artificial Intelligence and Data Science. He specializes in building intelligent AI systems and full-stack AI applications.",
    "skills": "Python, FastAPI, React, TypeScript, Machine Learning, Deep Learning, YOLOv8, NLP, CNN, Streamlit, SQL, Git, REST APIs.",
    "projects": "YOLOv8 Object Detection System, Facial Emotion Detection App, AI College Enquiry Chatbot, CNN-based Potato Disease Classification.",
    "strengths": "Strong problem-solving skills, full-stack AI development, real-world project implementation, clean UI design, and deployment experience."
}


def generate_response(user_input: str) -> str:
    user_input = user_input.lower().strip()
    conversation_history.append(user_input)

    if any(word in user_input for word in ["about", "who are you"]):
        return portfolio_data["about"]

    elif any(word in user_input for word in ["skill", "tech stack", "technology"]):
        return f"Here are Chirag's key skills:\n\n{portfolio_data['skills']}"

    elif any(word in user_input for word in ["project", "work", "build"]):
        return f"Here are some major AI projects built by Chirag:\n\n{portfolio_data['projects']}"

    elif any(word in user_input for word in ["strength", "why hire", "why should we hire"]):
        return portfolio_data["strengths"]

    elif any(word in user_input for word in ["experience"]):
        return "Chirag has hands-on experience building AI-powered systems, backend APIs, and deploying full-stack applications."

    elif any(word in user_input for word in ["previous", "last question"]):
        if len(conversation_history) > 1:
            return f"You previously asked about: '{conversation_history[-2]}'"
        else:
            return "This is the start of our conversation."

    elif any(word in user_input for word in ["hello", "hi", "hey"]):
        return "Hello 👋 I'm Chirag's AI Assistant. Ask me about his skills, projects, or experience."

    else:
        return (
            "I can help you explore Chirag's skills, AI projects, technical expertise, and strengths. "
            "Try asking about skills, projects, or experience!"
        )


@app.post("/chat")
async def chat(request: ChatRequest):
    response_text = generate_response(request.message)
    return {"response": response_text}