"""Module containing ACI tool definition/handler to read a handbook section"""

import os
from utils import get_filepath


def read_section(section_number):
    """Reads content of a training manual section file in the content folder."""
    try:
        # Get the file path to the section
        file_path = get_filepath(filename=f"section_{section_number}.txt")

        # Early return if the file cannot be found
        if not os.path.exists(file_path):
            return {"status": "error", "message": f"Training section {section_number} not found"}

        # Open the contents in read-only mode
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        return {
            "status": "success",
            "section_number": section_number,
            "content": content,
            "length": len(content),
        }
    # Broadly catching all exceptions for now - would add
    # more granular handling once specific instances known
    except Exception as e:
        return {"status": "error", "message": f"Failed to read section: {str(e)}"}


# OpenAI API tool definition spec
read_section_tool_definition = {
    "type": "function",
    "function": {
        "name": "read_section",
        "description": "Reads the content of an existing training manual section. "
        "Use this to view training documentation that has been written. "
        "Use this when you need more information about a section or when "
        "the user instructs you to read something in the handbook.",
        "parameters": {
            "type": "object",
            "properties": {
                "section_number": {
                    "type": "integer",
                    "description": "The section number to read (e.g., 1, 2, 3)",
                }
            },
            "required": ["section_number"],
            "additionalProperties": False,
        },
        "strict": True,
    },
}
