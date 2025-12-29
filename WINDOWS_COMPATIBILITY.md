# Windows Compatibility Updates

This document outlines the changes made to ensure the agentic-ai-with-mcp-and-strands project works seamlessly on Windows systems.

## Changes Made

### 1. Shell Script Conversion
- **Original**: `agentcore/runtime/setup_cognito.sh` (Unix shell script)
- **New**: `agentcore/runtime/setup_cognito.bat` (Windows batch file)
- **Changes**:
  - Converted bash syntax to Windows batch syntax
  - Replaced `jq` JSON parsing with AWS CLI `--query` and `--output text`
  - Updated environment variable syntax (`$VAR` → `%VAR%`)
  - Changed output redirection (`> /dev/null` → `>nul 2>&1`)

### 2. Python Shebang Removal
- **File**: `strands_multi_agent_example/teachers_assistant.py`
- **Change**: Removed `#!/usr/bin/env python3` shebang line
- **Reason**: Shebang lines are Unix-specific and not needed on Windows

### 3. Shell Tool Updates
- **File**: `strands_multi_agent_example/computer_science_assistant.py`
- **Change**: Updated to use Windows-compatible shell tools
- **Implementation**: Added fallback import for `windows_shell` tool

### 4. Windows-Specific Requirements
- **New File**: `requirements-windows.txt`
- **Added Dependencies**:
  - `pywin32>=227` - Windows API access
  - `wmi>=1.5.1` - Windows Management Instrumentation
  - `psutil>=5.8.0` - Cross-platform system utilities

### 5. Automated Setup Script
- **New File**: `setup-windows.bat`
- **Features**:
  - Automated virtual environment creation
  - Windows-specific dependency installation
  - Error checking for Python and pip availability
  - User-friendly setup process

### 6. Documentation Updates
- **File**: `README.md`
- **Updates**:
  - Added Windows-specific installation instructions
  - Updated troubleshooting section with Windows-specific solutions
  - Added path handling guidance for Windows

## Windows-Specific Considerations

### Command Line Tools
- Use `cmd.exe` syntax for shell commands
- Replace Unix commands with Windows equivalents:
  - `ls` → `dir`
  - `cat` → `type`
  - `grep` → `findstr`
  - `ps` → `tasklist`

### Path Handling
- Use backslashes (`\`) or raw strings for Windows paths
- Example: `r"C:\Users\username\file.txt"`

### Environment Variables
- Set using `set VARIABLE=value` in batch files
- Access using `%VARIABLE%` syntax

### PowerShell Alternative
For advanced shell operations, consider using PowerShell:
```batch
powershell -Command "Get-Process | Where-Object {$_.Name -eq 'python'}"
```

## Testing on Windows

### Prerequisites
1. Windows 10 or later
2. Python 3.8+ installed from python.org
3. Git for Windows (optional, for cloning)

### Quick Test
1. Run `setup-windows.bat`
2. Activate environment: `venv\Scripts\activate`
3. Test basic functionality: `python strands_multi_agent_example\teachers_assistant.py`

### Verification Steps
1. Verify virtual environment creation
2. Check all dependencies install correctly
3. Test shell command execution
4. Verify file operations work with Windows paths

## Known Limitations

1. Some Unix-specific tools may not have direct Windows equivalents
2. File permissions work differently on Windows
3. Process management differs between Unix and Windows
4. Network tools may have different syntax

## Future Improvements

1. Add PowerShell integration for advanced shell operations
2. Create Windows service wrappers for long-running agents
3. Add Windows-specific monitoring and logging
4. Implement Windows registry integration if needed

## Support

For Windows-specific issues:
1. Check the troubleshooting section in README.md
2. Verify Python and pip are correctly installed
3. Ensure Windows Defender or antivirus isn't blocking Python execution
4. Check Windows path length limitations (260 character limit in older versions)