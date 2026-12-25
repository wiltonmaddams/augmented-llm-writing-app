"""Module containing utility functions to manage chats and get filepaths"""

import os
from datetime import datetime, timedelta
import streamlit as st

MAX_CHAT_PER_MIN = 10


def get_filepath(filename, directory="content"):
    """Returns the absolute path to the filename nested inside directory"""
    return os.path.join(os.path.dirname(__file__), directory, filename)


def handle_submit():
    """Tracks when the first and how many total messages have been sent in a 1 minute interval"""
    # If this is the first message of the minute interval
    if st.session_state.message_tracker["counter"] == 0:
        st.session_state.message_tracker["counter"] = 1
        st.session_state.message_tracker["start_time"] = datetime.now()
    # Just increment the count if a minute has not
    # passed since the first send
    elif (
        st.session_state.message_tracker["start_time"] is not None
        and st.session_state.message_tracker["start_time"] + timedelta(seconds=60) > datetime.now()
    ):
        st.session_state.message_tracker["counter"] += 1
    # Otherwise reset if the minute has passed
    elif (
        st.session_state.message_tracker["start_time"] is not None
        and st.session_state.message_tracker["start_time"] + timedelta(seconds=60) <= datetime.now()
    ):
        st.session_state.message_tracker["counter"] = 0
        st.session_state.message_tracker["start_time"] = None


def get_remaining_wait():
    """Returns amount of seconds to wait until chat submit is enabled again"""
    return round(
        (
            st.session_state.message_tracker["start_time"] + timedelta(seconds=60) - datetime.now()
        ).total_seconds()
    )


def can_submit_chat_message():
    """Determines if a chat message is able to be sent based on rate limits"""
    if st.session_state.message_tracker["start_time"] is not None:
        return (
            True
            if st.session_state.message_tracker["counter"] < MAX_CHAT_PER_MIN
            else (
                st.session_state.message_tracker["start_time"] + timedelta(seconds=60)
                <= datetime.now()
            )
        )
    else:
        return True
