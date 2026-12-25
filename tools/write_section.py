"""Module containing ACI tool definition/handler to create/edit a handbook section"""

import os
from utils import get_filepath


def write_section(section_number, content):
    """Writes content to a training manual section file in the content folder."""
    try:
        # Define the name of the section to be written
        section_name = f"section_{section_number}.txt"

        # Get the file path to write to
        file_path = get_filepath(filename=section_name)

        # Create the file path to write to (if it doesn't exist)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        # Write the content to the file
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)

        return {
            "status": "success",
            "message": f"Training section {section_number} saved successfully",
            "filename": section_name,
            "length": len(content),
        }
    # Broadly catching all exceptions for now - would add
    # more granular handling once specific instances known
    except Exception as e:
        return {"status": "error", "message": f"Failed to write section: {str(e)}"}


# OpenAI API tool definition spec
write_section_tool_definition = {
    "type": "function",
    "function": {
        "name": "write_section",
        "description": "Writes or revises the content of a training manual section. "
        "Use this to create new sections or update existing training documentation. "
        "When revising, rewrite the whole section, but any un-revised portions of the "
        "original file must remain exactly as they were before. When creating a new section, "
        "just to be sure, first ask the user to confirm what section number should be used.",
        "parameters": {
            "type": "object",
            "properties": {
                "section_number": {
                    "type": "integer",
                    "description": "The section number (e.g., 1, 2, 3)",
                },
                "content": {
                    "type": "string",
                    "description": "The complete section content to write",
                },
            },
            "required": ["section_number", "content"],
            "additionalProperties": False,
        },
        "strict": True,
    },
}
