import streamlit as st
from dotenv import load_dotenv
load_dotenv()

from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
from langchain_groq import ChatGroq

# Set page configuration with a custom title and emoji
st.set_page_config(
    page_title="Funny Agent Chatbot",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom premium styling via CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');
    
    /* Apply main font */
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }
    
    /* Main container styling */
    .main .block-container {
        padding-top: 2rem;
        max-width: 750px;
    }
    
    /* Sleek gradient title */
    .title-gradient {
        background: linear-gradient(135deg, #FF6B6B 0%, #FF8E53 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    .subtitle {
        color: #888888;
        font-size: 1.1rem;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    /* Style st.chat_message container backgrounds */
    [data-testid="chatAvatarIcon-user"] {
        background-color: #FF8E53 !important;
    }
    [data-testid="chatAvatarIcon-assistant"] {
        background-color: #FF6B6B !important;
    }
</style>
""", unsafe_allow_html=True)

# Render premium header
st.markdown('<div class="title-gradient">Funny Agent</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Chat with a funny AI assistant powered by Groq & Streamlit</div>', unsafe_allow_html=True)

# Initialize ChatGroq model
@st.cache_resource
def get_model():
    return ChatGroq(model="llama-3.1-8b-instant")

try:
    model = get_model()
except Exception as e:
    st.error(f"Error initializing ChatGroq: {e}")
    st.stop()

# Initialize session state for messages if not present
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="You are funny agent")
    ]

# Sidebar helper to clear chat
with st.sidebar:
    st.title("Settings")
    if st.button("Reset Chat", use_container_width=True):
        st.session_state.messages = [
            SystemMessage(content="You are funny agent")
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

# Accept user input
if prompt := st.chat_input("Say something funny..."):
    # Display user message in chat container
    with st.chat_message("user"):
        st.write(prompt)
    
    # Append user message to history
    st.session_state.messages.append(HumanMessage(content=prompt))
    
    # Get and render AI response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        with st.spinner("Generating witty response..."):
            try:
                response = model.invoke(st.session_state.messages)
                message_placeholder.markdown(response.content)
                # Append AI response to history
                st.session_state.messages.append(AIMessage(content=response.content))
            except Exception as e:
                st.error(f"Error calling model: {e}")
