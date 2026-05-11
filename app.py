import streamlit as st
import json
import google.generativeai as genai

# Gemini API Key
genai.configure(api_key="AIzaSyClOm_D88b-SNeyXRygIpRUr6Jt8qoEVgo")

model = genai.GenerativeModel("gemini-2.0-flash")

# Load knowledge base
with open("knowledge_base.json", "r") as file:
    knowledge = json.load(file)

# Streamlit title
st.title("AutoStream AI Agent")

# Session memory
if "messages" not in st.session_state:
    st.session_state.messages = []

if "lead_stage" not in st.session_state:
    st.session_state.lead_stage = None

if "lead_data" not in st.session_state:
    st.session_state.lead_data = {}

# Show previous messages
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# User input
user_input = st.chat_input("Type your message")

# Lead capture function
def mock_lead_capture(name, email, platform):
    return f"Lead captured successfully: {name}, {email}, {platform}"

# Intent detection
def detect_intent(text):

    text = text.lower()

    if any(word in text for word in ["buy", "signup", "sign up", "interested", "want pro"]):
        return "high_intent"

    elif any(word in text for word in ["price", "pricing", "plan", "feature"]):
        return "product_query"

    else:
        return "general"

# Search knowledge base
def search_knowledge(query):

    results = []

    for item in knowledge:

        if any(word in query.lower() for word in item["topic"].lower().split()):
            results.append(item["content"])

    return "\n".join(results)

# Main chatbot logic
if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    st.chat_message("user").write(user_input)

    response = ""

    # Lead flow
    if st.session_state.lead_stage == "ask_name":

        st.session_state.lead_data["name"] = user_input
        st.session_state.lead_stage = "ask_email"

        response = "Please provide your email."

    elif st.session_state.lead_stage == "ask_email":

        st.session_state.lead_data["email"] = user_input
        st.session_state.lead_stage = "ask_platform"

        response = "Which creator platform do you use? (YouTube, Instagram, etc.)"

    elif st.session_state.lead_stage == "ask_platform":

        st.session_state.lead_data["platform"] = user_input

        result = mock_lead_capture(
            st.session_state.lead_data["name"],
            st.session_state.lead_data["email"],
            st.session_state.lead_data["platform"]
        )

        response = result

        st.session_state.lead_stage = None

    else:

        intent = detect_intent(user_input)

        if intent == "product_query":

            kb_answer = search_knowledge(user_input)

            if kb_answer:
                response = kb_answer
            else:
                response = "Please ask about pricing, plans, or policies."

        elif intent == "high_intent":

            response = "Great! I'd love to help you get started. What is your name?"

            st.session_state.lead_stage = "ask_name"

        else:

            response = "Hello! I am AutoStream AI Agent. Ask me about pricing, plans, or features."

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    st.chat_message("assistant").write(response)