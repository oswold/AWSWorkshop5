"""Windows-compatible shell tool for Strands agents."""
import subprocess
from typing import Any
from strands.types.tools import ToolUse, ToolResult

TOOL_SPEC = {
    "name": "windows_shell",
    "description": "Execute shell commands on Windows using cmd.exe",
    "inputSchema": {
        "json": {
            "type": "object",
            "properties": {
                "command": {
                    "type": "string",
                    "description": "The shell command to execute"
                }
            },
            "required": ["command"]
        }
    }
}

def windows_shell(tool_use: ToolUse, **kwargs: Any) -> ToolResult:
    """Execute a shell command on Windows."""
    tool_use_id = tool_use["toolUseId"]
    command = tool_use["input"]["command"]
    
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30
        )
        output = result.stdout + result.stderr
        status = "success" if result.returncode == 0 else "error"
        
        return {
            "toolUseId": tool_use_id,
            "status": status,
            "content": [{"text": output or "Command executed successfully"}]
        }
    except Exception as e:
        return {
            "toolUseId": tool_use_id,
            "status": "error",
            "content": [{"text": f"Error executing command: {str(e)}"}]
        }
