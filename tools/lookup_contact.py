"""Module containing ACI tool definition/handler to lookup a contact"""

import json
import os
import re
from utils import get_filepath


def lookup_contact(contact_name_or_job_title):
    """Looks up team member or contact information from the team directory."""
    try:
        # Get the file path to the team directory
        file_path = get_filepath(filename="team_directory.json")

        # Early return if the file cannot be found
        if not os.path.exists(file_path):
            return {"status": "error", "message": "Team directory not found"}

        # Open the directory contents in read-only mode
        with open(file_path, "r", encoding="utf-8") as f:
            contacts = json.load(f)

        # Search for the contact (case-insensitive)
        contact_info = None
        contact_name = None
        for name, description in contacts.items():
            # Strip/lower prior to comparison
            if name.strip().lower() == contact_name_or_job_title.strip().lower():
                contact_name = name
                contact_info = description
                break
            elif re.search(contact_name_or_job_title.strip().lower(), description.strip().lower()):
                contact_name = name
                contact_info = description
                break

        if contact_info:
            return {"status": "success", "contact": contact_name, "description": contact_info}
        else:
            # Show available contacts if not found
            # to help user find who they
            # may be looking for
            available = list(contacts.keys())
            return {
                "status": "not_found",
                "message": f"Contact or Job Title '{contact_name_or_job_title}' not found",
                "available_contacts": available,
            }
    # Broadly catching all exceptions for now - would add
    # more granular handling once specific instances known
    except Exception as e:
        return {"status": "error", "message": f"Failed to lookup contact: {str(e)}"}


# OpenAI API tool definition spec
lookup_contact_tool_definition = {
    "type": "function",
    "function": {
        "name": "lookup_contact",
        "description": "Looks up information about team members and key contacts "
        "from the team directory. Use this to retrieve contact details and role information. "
        "Use this when unsure of a reference the user makes to a person or job role.",
        "parameters": {
            "type": "object",
            "properties": {
                "contact_name_or_job_title": {
                    "type": "string",
                    "description": "The name or job title of the person to look up (e.g., 'John Doe', 'IT Support', 'HR Director')",
                }
            },
            "required": ["contact_name_or_job_title"],
            "additionalProperties": False,
        },
        "strict": True,
    },
}
