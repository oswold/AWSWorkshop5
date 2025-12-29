from typing import Any
from strands.types.tools import ToolUse, ToolResult
from collections import Counter

TOOL_SPEC = {
    "name": "char_counter",
    "description": "Counts characters in a given text, providing both total count and individual character frequencies",
    "inputSchema": {
        "json": {
            "type": "object",
            "properties": {
                "text": {
                    "type": "string",
                    "description": "The text to analyze for character counts"
                },
                "include_spaces": {
                    "type": "boolean",
                    "description": "Whether to include spaces in the character count",
                    "default": True
                },
                "case_sensitive": {
                    "type": "boolean",
                    "description": "Whether to treat uppercase and lowercase letters as different characters",
                    "default": False
                }
            },
            "required": ["text"]
        }
    }
}

def char_counter(tool_use: ToolUse, **kwargs: Any) -> ToolResult:
    """
    Counts characters in a given text, providing both total count and individual character frequencies.
    
    Args:
        text (str): The text to analyze for character counts
        include_spaces (bool, optional): Whether to include spaces in the count. Defaults to True.
        case_sensitive (bool, optional): Whether to treat uppercase and lowercase as different. Defaults to False.
    
    Returns:
        ToolResult: Character count statistics including total count and frequency distribution
    """
    tool_use_id = tool_use["toolUseId"]
    text = tool_use["input"]["text"]
    include_spaces = tool_use["input"].get("include_spaces", True)
    case_sensitive = tool_use["input"].get("case_sensitive", False)
    
    # Process the text based on parameters
    if not case_sensitive:
        text = text.lower()
    
    if not include_spaces:
        text = text.replace(" ", "")
    
    # Get total count
    total_count = len(text)
    
    # Get character frequency
    char_freq = Counter(text)
    
    # Format the frequency distribution
    freq_list = sorted(char_freq.items(), key=lambda x: (-x[1], x[0]))
    freq_str = "\n".join([f"'{char}': {count}" for char, count in freq_list])
    
    result = f"Total characters: {total_count}\n\nCharacter frequency:\n{freq_str}"
    
    return {
        "toolUseId": tool_use_id,
        "status": "success",
        "content": [{"text": result}]
    }