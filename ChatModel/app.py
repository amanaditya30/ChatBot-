import streamlit as st
from dotenv import load_dotenv
load_dotenv()

from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
from langchain_groq import ChatGroq

# Define the personas and their matching system prompts
persona_prompts = {
    "Funny Mode": "You are funny agent",
    "Angry Mode": "You are angry agent",
    "Sad Mode": "You are sad agent",
    "Normal Mode": "You are normal agent"
}

# Define visual theme gradients matching the persona's vibe
gradients = {
    "Funny Mode": "linear-gradient(135deg, #FF6B6B 0%, #FF8E53 100%)",
    "Angry Mode": "linear-gradient(135deg, #E52D27 0%, #B31217 100%)",
    "Sad Mode": "linear-gradient(135deg, #3A7BD5 0%, #3A6073 100%)",
    "Normal Mode": "linear-gradient(135deg, #2193b0 0%, #6dd5ed 100%)"
}

# Define dynamic input placeholders
input_placeholders = {
    "Funny Mode": "Say something funny...",
    "Angry Mode": "Say something to make me mad...",
    "Sad Mode": "Say something to make me cry...",
    "Normal Mode": "Ask me a question..."
}

# Initialize session state for persona and messages
if "current_persona" not in st.session_state:
    st.session_state.current_persona = "Funny Mode"

if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content=persona_prompts[st.session_state.current_persona])
    ]

# Set page configuration
st.set_page_config(
    page_title=f"{st.session_state.current_persona} Chatbot",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Apply dynamic custom CSS styling based on the active persona
active_gradient = gradients[st.session_state.current_persona]
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');
    
    /* Apply main font */
    html, body, [class*="css"] {{
        font-family: 'Outfit', sans-serif;
    }}
    
    /* Main container styling */
    .main .block-container {{
        padding-top: 2rem;
        max-width: 750px;
    }}
    
    /* Sleek dynamic gradient title */
    .title-gradient {{
        background: {active_gradient};
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 0.5rem;
    }}
    
    .subtitle {{
        color: #888888;
        font-size: 1.1rem;
        text-align: center;
        margin-bottom: 2rem;
    }}
</style>
""", unsafe_allow_html=True)

# Render headers dynamically
st.markdown(f'<div class="title-gradient">{st.session_state.current_persona}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="subtitle">Chat with an agent configured to be in {st.session_state.current_persona.lower()}</div>', unsafe_allow_html=True)

# Initialize ChatGroq model
@st.cache_resource
def get_model():
    return ChatGroq(model="llama-3.1-8b-instant")

try:
    model = get_model()
except Exception as e:
    st.error(f"Error initializing ChatGroq: {e}")
    st.stop()

# Sidebar for configuration and resetting
with st.sidebar:
    st.title("Configuration")
    
    selected_persona = st.selectbox(
        "AI Agent Persona",
        options=list(persona_prompts.keys()),
        index=list(persona_prompts.keys()).index(st.session_state.current_persona)
    )
    
    # If the user switches the persona, reset the chat with the new SystemMessage
    if selected_persona != st.session_state.current_persona:
        st.session_state.current_persona = selected_persona
        st.session_state.messages = [
            SystemMessage(content=persona_prompts[selected_persona])
        ]
        st.rerun()
        
    st.markdown("---")
    if st.button("Reset Chat", use_container_width=True):
        st.session_state.messages = [
            SystemMessage(content=persona_prompts[st.session_state.current_persona])
        ]
        st.rerun()

# Display chat messages from history
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

# Accept user input based on current persona
placeholder_text = input_placeholders[st.session_state.current_persona]
if prompt := st.chat_input(placeholder_text):
    # Display user message in chat container
    with st.chat_message("user"):
        st.write(prompt)
    
    # Append user message to history
    st.session_state.messages.append(HumanMessage(content=prompt))
    
    # Get and render AI response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        with st.spinner("Processing response..."):
            try:
                response = model.invoke(st.session_state.messages)
                message_placeholder.markdown(response.content)
                # Append AI response to history
                st.session_state.messages.append(AIMessage(content=response.content))
            except Exception as e:
                st.error(f"Error calling model: {e}")
