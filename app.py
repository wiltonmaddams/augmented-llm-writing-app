#!/usr/bin/env python3
"""Main Application Module"""

from openai import OpenAI
import streamlit as st
from components import intro_section, tool_execution_info
from tools.handler import get_openai_completion_with_tools
from utils import (
    MAX_CHAT_PER_MIN,
    can_submit_chat_message,
    get_remaining_wait,
    handle_submit,
)

# Configure Streamlit page settings
st.set_page_config(
    page_title="HR Employee Handbook Manager",
    page_icon="🖊️",
    layout="wide",
    initial_sidebar_state="expanded",  # Provides app overview
)

# Initialize basic session state variables
if "openai_client" not in st.session_state:
    # Initialize an instance of the OpenAI client
    # Pass an `api_key` argument to the constructor
    # using Streamlit's secret storage mechanism
    # or set/load using your preferred method
    st.session_state.openai_client = OpenAI(api_key=st.secrets["openai_api_key"])
if "messages" not in st.session_state:
    st.session_state.messages = []
if "tool_calls" not in st.session_state:
    st.session_state.tool_calls = {}
if "message_tracker" not in st.session_state:
    st.session_state.message_tracker = {"counter": 0, "start_time": None}

# Main Section
intro_section()

# Display chat history
for i, message in enumerate(st.session_state.messages):
    with st.chat_message(message["role"]):
        # Render the output
        st.markdown(message["content"])

        # Check if there's tool info at this
        # message index - if so, display it
        if i in st.session_state.tool_calls:
            # Renders the details
            tool_execution_info(st.session_state.tool_calls[i])

# Handle user input
prompt = st.chat_input(
    "Help me create training documentation...",
    on_submit=handle_submit,
    max_chars=256,
)
# Add warning/disclaimer underneath chat input
st.bottom.caption(
    f"Maximum of {MAX_CHAT_PER_MIN} sent messages per minute. Do not include any confidential or sensitive information. AI can make mistakes, please always double-check responses."
)

# Validation for rate limiting purposes
if not can_submit_chat_message():
    st.warning(
        f"Maximum messages exceeded. Please wait {get_remaining_wait()} seconds until trying again.",
        icon="⚠️",
    )
elif prompt:
    prompt = prompt.strip()
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display assistant response
    with st.chat_message("assistant"):
        with st.skeleton():
            try:
                # Get completion with tool support
                assistant_reply, updated_messages, tool_call_info = (
                    get_openai_completion_with_tools(
                        client=st.session_state.openai_client, messages=st.session_state.messages
                    )
                )
                if tool_call_info:
                    tool_execution_info(tool_call_info)

                # Display the assistant reply
                st.markdown(assistant_reply)

                # Filter updated_messages to only include user messages
                # and final assistant responses. Exclude tool call messages
                # and tool result messages
                filtered_messages = []
                for msg in updated_messages:
                    if msg["role"] == "user":
                        filtered_messages.append(msg)
                    elif msg["role"] == "assistant" and not msg.get("tool_calls"):
                        filtered_messages.append(msg)

                # Update chat history with filtered messages
                st.session_state.messages = filtered_messages

                # If there was a tool call, store it, but indexed separately
                # by message position
                if tool_call_info:
                    # Find the assistant message that corresponds to this tool call
                    # It should be the last assistant message in filtered_messages
                    for idx in range(len(st.session_state.messages) - 1, -1, -1):
                        if st.session_state.messages[idx]["role"] == "assistant":
                            st.session_state.tool_calls[idx] = tool_call_info
                            break
            # Broadly catching all exceptions for now - would add
            # more granular handling once specific instances known
            except Exception as e:
                st.error(f"Error creating chat completion: {str(e)}")
                # Provide more details about the error as available
                if hasattr(e, "response"):
                    st.write("Response details:", e.response)
