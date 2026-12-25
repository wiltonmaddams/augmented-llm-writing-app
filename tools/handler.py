"""
Module containing tool handler infrastructure and API completions support.

Supports modularity. To add a new tool, simply:
1. Create a new Python file in the tools directory which will contain the function
2. Define the function and its tool_definition dictionary (following OpenAI's schema)
3. Import the function and tool_definition into this file
4. Add the function to the FUNCTION_REGISTRY constant below
5. Add the tool_definition to the TOOLS list constant below
"""

import json
from tools.write_section import write_section, write_section_tool_definition
from tools.read_section import read_section, read_section_tool_definition
from tools.delete_section import delete_section, delete_section_tool_definition
from tools.lookup_contact import lookup_contact, lookup_contact_tool_definition

# Function registry - new tool functions go here
FUNCTION_REGISTRY = {
    "read_section": read_section,
    "write_section": write_section,
    "delete_section": delete_section,
    "lookup_contact": lookup_contact,
}

# Tool definitions - new tool definitions go here
TOOLS = [
    read_section_tool_definition,
    write_section_tool_definition,
    delete_section_tool_definition,
    lookup_contact_tool_definition,
]

# OpenAI LLM to use
MODEL_NAME = "gpt-4o-mini"


def process_tool_calls(response):
    """
    Extracts function call details from the OpenAI API response.
    """
    # Get the message from the API response
    message = response.choices[0].message

    # A specific key must be in the message dictionary
    if not hasattr(message, "tool_calls") or not message.tool_calls:
        return None

    # Get the first tool call (supporting one for now)
    tool_call = message.tool_calls[0]

    # Extract the function name and arguments
    function_name = tool_call.function.name
    function_args = json.loads(tool_call.function.arguments)

    return {"id": tool_call.id, "function_name": function_name, "function_args": function_args}


def execute_function(function_name, function_args):
    """
    Executes a function from the registry with the provided arguments.
    """
    # Check first that the specified function is supported
    if function_name in FUNCTION_REGISTRY:
        return FUNCTION_REGISTRY[function_name](**function_args)
    else:
        return {"error": f"Unknown function: {function_name}"}


def get_openai_completion_with_tools(client, messages):
    """
    Gets a completion from the specified OpenAI LLM, handling/appending tool calls if necessary.

    Args:
        client: OpenAI API client instance
        messages: List of message dictionaries with role and content keys

    Returns:
        tuple: (response_content, updated_messages, tool_call_info)
    """
    # Step 1: Initial request with tools - handle exceptions where invoked
    response = client.chat.completions.create(model=MODEL_NAME, messages=messages, tools=TOOLS)

    # Step 2: Check for tool function calls in the response
    tool_call = process_tool_calls(response)
    tool_call_info = None
    if not tool_call:
        # No tool call, return regular response
        return (
            response.choices[0].message.content,
            messages
            + [{"role": "assistant", "content": response.choices[0].message.content.strip()}],
            tool_call_info,
        )

    # Step 3: If there is a tool to call, execute its function
    function_name = tool_call["function_name"]
    function_args = tool_call["function_args"]
    tool_call_result = execute_function(function_name, function_args)
    tool_call_info = {
        "id": tool_call["id"],
        "function_name": function_name,
        "function_args": function_args,
        "result": tool_call_result,
    }

    # Step 4: Update messages with the tool call/its result
    updated_messages = messages.copy()

    # Add the tool call info to the the assistant's message
    # to associate the response with the tool call
    updated_messages.append(
        {
            "role": "assistant",
            "content": response.choices[0].message.content,
            "tool_calls": [
                {
                    "id": tool_call["id"],
                    "type": "function",
                    "function": {"name": function_name, "arguments": json.dumps(function_args)},
                }
            ],
        }
    )

    # And add the tool result
    updated_messages.append(
        {"role": "tool", "tool_call_id": tool_call["id"], "content": json.dumps(tool_call_result)}
    )

    # Step 5: Get the final response from the API, providing the LLM
    # with the additional knowledge of the tool having been called
    final_response = client.chat.completions.create(model=MODEL_NAME, messages=updated_messages)

    # Parse the final content from the assistant and add it to the update messages list
    final_content = final_response.choices[0].message.content
    updated_messages.append({"role": "assistant", "content": final_content})

    return final_content, updated_messages, tool_call_info
