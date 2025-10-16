from dataclasses import dataclass
import json
import logging

import azure.functions as func

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

# # Constants for the Azure Blob Storage container, file, and blob path
# _SNIPPET_NAME_PROPERTY_NAME = "snippetname"
# _SNIPPET_PROPERTY_NAME = "snippet"
# _BLOB_PATH = "snippets/{mcptoolargs." + _SNIPPET_NAME_PROPERTY_NAME + "}.json"


# @dataclass
# class ToolProperty:
#     propertyName: str
#     propertyType: str
#     description: str


# # Define the tool properties using the ToolProperty class
# tool_properties_save_snippets_object = [
#     ToolProperty(_SNIPPET_NAME_PROPERTY_NAME, "string", "The name of the snippet."),
#     ToolProperty(_SNIPPET_PROPERTY_NAME, "string", "The content of the snippet."),
# ]

# tool_properties_get_snippets_object = [ToolProperty(_SNIPPET_NAME_PROPERTY_NAME, "string", "The name of the snippet.")]

# # Convert the tool properties to JSON
# tool_properties_save_snippets_json = json.dumps([prop.__dict__ for prop in tool_properties_save_snippets_object])
# tool_properties_get_snippets_json = json.dumps([prop.__dict__ for prop in tool_properties_get_snippets_object])


@app.generic_trigger(
    arg_name="context",
    type="mcpToolTrigger",
    toolName="hello_mcp",
    description="Hello world.",
    toolProperties="[]",
)
def hello_mcp(context) -> str:
    """
    A simple function that returns a greeting message.

    Args:
        context: The trigger context (not used in this function).

    Returns:
        str: A greeting message.
    """
    return "Hello I am MCPTool!"
