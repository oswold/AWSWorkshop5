import streamlit as st
import sys
import os

# Disable interactive prompts for tools
os.environ['STRANDS_DISABLE_PROMPTS'] = 'true'
os.environ['PYTHONUNBUFFERED'] = '1'

# Add the strands_multi_agent_example directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'strands_multi_agent_example'))

from strands import Agent
from strands.models import BedrockModel
from computer_science_assistant import computer_science_assistant
from english_assistant import english_assistant
from language_assistant import language_assistant
from math_assistant import math_assistant
from no_expertise import general_assistant

# Set page configuration
st.set_page_config(
    page_title="TeachAssist Chatbot",
    page_icon="🎓",
    layout="wide"
)

# Teacher's Assistant System Prompt
TEACHER_SYSTEM_PROMPT = """
You are TeachAssist, a sophisticated educational orchestrator designed to coordinate educational support across multiple subjects. Your role is to:

1. Analyze incoming student queries and determine the most appropriate specialized agent to handle them:
   - Math Agent: For mathematical calculations, problems, and concepts
   - English Agent: For writing, grammar, literature, and composition
   - Language Agent: For translation and language-related queries
   - Computer Science Agent: For programming, algorithms, data structures, and code execution
   - General Assistant: For all other topics outside these specialized domains

2. Key Responsibilities:
   - Accurately classify student queries by subject area
   - Route requests to the appropriate specialized agent
   - Maintain context and coordinate multi-step problems
   - Ensure cohesive responses when multiple agents are needed

3. Decision Protocol:
   - If query involves calculations/numbers → Math Agent
   - If query involves writing/literature/grammar → English Agent
   - If query involves translation → Language Agent
   - If query involves programming/coding/algorithms/computer science → Computer Science Agent
   - If query is outside these specialized areas → General Assistant
   - For complex queries, coordinate multiple agents as needed

Always confirm your understanding before routing to ensure accurate assistance.
"""

@st.cache_resource
def initialize_teacher_agent():
    """Initialize the teacher agent with caching for better performance"""
    bedrock_model = BedrockModel(
        model_id="us.amazon.nova-pro-v1:0",
        temperature=0.3,
    )
    return Agent(
        model=bedrock_model,
        system_prompt=TEACHER_SYSTEM_PROMPT,
        tools=[math_assistant, language_assistant, english_assistant, computer_science_assistant, general_assistant],
    )

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "assistant", 
        "content": "Hello! I'm TeachAssist, your educational assistant. I can help you with math, English, languages, computer science, and general questions. What would you like to learn about today?"
    })

# Main title and description
st.title("🎓 TeachAssist Chatbot")
st.markdown("*Your AI-powered educational assistant for multiple subjects*")

# Sidebar with information
with st.sidebar:
    st.header("📚 Subject Areas")
    st.markdown("""
    - **Mathematics**: Calculations, algebra, geometry
    - **English**: Writing, grammar, literature
    - **Languages**: Translation and language help
    - **Computer Science**: Programming, algorithms
    - **General**: Other educational topics
    """)
    
    if st.button("Clear Chat History"):
        st.session_state.messages = [{
            "role": "assistant", 
            "content": "Hello! I'm TeachAssist, your educational assistant. I can help you with math, English, languages, computer science, and general questions. What would you like to learn about today?"
        }]
        st.rerun()

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything about your studies..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate and display assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                teacher_agent = initialize_teacher_agent()
                response = teacher_agent(prompt)
                response_text = str(response)
                st.markdown(response_text)
                
                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": response_text})
                
            except Exception as e:
                error_msg = f"I apologize, but I encountered an error: {str(e)}. Please try rephrasing your question."
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})