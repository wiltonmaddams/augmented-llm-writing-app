"""Module containing functions used to generate UI components"""
import streamlit as st


def tool_execution_info(tool_call_info):
    """Renders a JSON display of tool call execution details"""
    st.info(f"""
        🔧 **Tool Executed:** `{tool_call_info['function_name']}`
            
        **Input:**
        ```json
        {tool_call_info['function_args']}
        ```

        **Output:**
        ```json
        {tool_call_info['result']}
        ```
    """)


def intro_section():
    """Renders an introductory title and explanatory copy in a sidebar"""
    st.title("🖊️ HR Employee Handbook Manager")
    with st.sidebar:
        st.header("📝 Overview")
        st.text(
            "This application is an augmented LLM writing assistant "
            "that allows a fictitious HR professional to easily manage their company's employee handbook."
        )
        st.markdown(
            """
                The user chats with an OpenAI LLM and can direct it to use custom tools that:
                - Read handbook sections
                - Create new or edit existing sections
                - Delete sections
                - Look up employee information by name or job title
            """
        )
        st.text(
            "If the LLM chooses a custom tool to respond, the assistant message will show "
            "which tool was called and with what arguments."
        )
        st.text("Get started by using the provided example prompts or feel free to write your own!")

    st.markdown("## Chat")
    st.text("🧠 Need inspiration? Examples of prompts which will use custom tools include:")
    st.markdown("""
        ```
        > Describe the tools to which you have access.
        > Read Section 1 of the employee handbook and summarize it.
        > Write a new handbook section that says 'Hello, world! This is the content of a new section.', then read the new section's contents back to me.
        > Look up Jane Doe's role at the company.
        > Revise Section 3 so that it describes Jane Doe's role at the company, then read the revised section's contents back to me.
        > Delete Section 3.
        > Who is the Safety Director at the company?
        ```
    """)
