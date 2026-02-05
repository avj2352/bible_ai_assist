"""
    UI Layer
    Contains the main UI logic for the Bible AI Assistant app.
"""

import streamlit as st
import time
# ..custom
from agent import get_agent_response

# Initialize theme in session state
if "theme" not in st.session_state:
    st.session_state.theme = "dark"

def toggle_theme():
    if st.session_state.theme == "light":
        st.session_state.theme = "dark"
    else:
        st.session_state.theme = "light"

# Determine theme colors and icon
is_dark = st.session_state.theme == "dark"
bg_color = "#0e1117" if is_dark else "#ffffff"
dialog_bg_color = "#003049" if is_dark else "#0096c7"
text_color = "#fafafa" if is_dark else "#31333F"
btn_icon = "🌞" if is_dark else "🌙"

# Toggle button - position and styling
st.markdown(
    f"""
    <style>
    /* Apply theme colors to the main app container */
    .stApp {{
        background-color: {bg_color};
        color: {text_color};
    }}
    
    /* Target the first button in the app (our theme toggle) */
    /* Position it in the top right, simulating a navbar placement */
    /* Using [data-testid="stButton"] for better reliability */
    div[data-testid="stButton"]:nth-of-type(1) {{
        position: fixed !important;
        top: 10px !important;
        right: 7rem !important;
        z-index: 1000000 !important;
        width: 38px; /* Constrain wrapper width to avoid clicking empty space */
        height: 38px;
    }}

    div.stApp div.stChatMessage {{
        background-color: {dialog_bg_color};            
        color: black;
    }}
    
    /* Specific styling for the theme toggle button */
    div[data-testid="stButton"]:nth-of-type(1) button {{
        background-color: transparent;        
        color: {text_color};
        border-radius: 50%;
        width: 100%;
        height: 100%;
        padding: 0;
        display: flex;
        justify-content: center;
        align-items: center;
        font-size: 1.2rem;
        transition: all 0.3s ease;
        box-shadow: 0 2px 5px rgba(0,0,0,0.2);
    }}
    
    div[data-testid="stButton"]:nth-of-type(1) button:hover {{
        background-color: rgba(128, 128, 128, 0.2);
        color: {text_color};        
        transform: scale(1.1);
        box-shadow: 0 4px 8px rgba(0,0,0,0.3);
    }}
    
    div[data-testid="stButton"]:nth-of-type(1) button:active {{
        transform: scale(0.95);
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# Theme Toggle Button
st.button(btn_icon, on_click=toggle_theme)

###################################### App State Management ######################################

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

####################################### Main App Content #######################################

# Main App Content
st.write("""
# Bible AI Assistant 📖 
_Assist Bible reader with AI enabled features._
""")

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message['content'])

# Handle user input
if prompt := st.chat_input("Enter your question here..."):
    # Display user message immediately
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Get agent response with loading indicator
    with st.spinner("Thinking..."):
        time.sleep(1)
        agent_response = get_agent_response(st.session_state.messages)
    
    st.session_state.messages.append(agent_response)
    st.rerun()
