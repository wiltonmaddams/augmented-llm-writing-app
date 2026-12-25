"""Module containing ACI tool definition/handler to delete a handbook section"""

import os
from utils import get_filepath


def delete_section(section_number):
    """Deletes a training manual section file in the content folder."""
    try:
        # Get the file path to the section
        file_path = get_filepath(filename=f"section_{section_number}.txt")

        # Early return if the file cannot be found
        if not os.path.exists(file_path):
            return {"status": "error", "message": f"Training section {section_number} not found"}

        # Delete the file
        os.remove(file_path)

        return {
            "status": "success",
            "message": f"Training section {section_number} deleted successfully",
            "filename": f"section_{section_number}.txt",
        }
    # Broadly catching all exceptions for now - would add
    # more granular handling once specific instances known
    except Exception as e:
        return {"status": "error", "message": f"Failed to delete section: {str(e)}"}


# OpenAI API tool definition spec
delete_section_tool_definition = {
    "type": "function",
    "function": {
        "name": "delete_section",
        "description": "Deletes a training manual section file. "
        "Use this to remove sections that are no longer needed. "
        "Only use this if the user sounds completely certain that "
        "the file should be deleted. If the file seems like it should "
        "be deleted but the user has not indicated that it should be, ask them.",
        "parameters": {
            "type": "object",
            "properties": {
                "section_number": {
                    "type": "integer",
                    "description": "The section number to delete (e.g., 1, 2, 3)",
                }
            },
            "required": ["section_number"],
            "additionalProperties": False,
        },
        "strict": True,
    },
}
