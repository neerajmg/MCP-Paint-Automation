# MCP Paint Automation Assignment

## Overview
This project demonstrates **agentic automation** using the **Model Context Protocol (MCP)** to control Microsoft Paint. An AI agent (Claude) autonomously uses MCP tools to create drawings in Paint without manual intervention.

## What is MCP?
Model Context Protocol (MCP) is a standardized way for AI models to interact with external tools and services. It enables AI agents to:
- Discover available tools
- Execute tools autonomously
- Chain multiple tool calls to complete complex tasks

## Project Structure

### Main Files
- **`agentic_paint.py`** - The AI agent that autonomously controls Paint
- **`mcp_server_image.py`** - MCP server with tools for creating drawings
- **`mcp_client.py`** - Basic MCP client example
- **`mcp_drawing.png`** - Generated drawing output

### Other Versions (Development)
- `mcp_server_custom.py` - GUI automation attempt with custom coordinates
- `mcp_server_v2.py` - Improved GUI automation version
- `mcp_server_final.py` - Alternative GUI approach
- `find_coordinates_interactive.py` - Tool for finding Paint button positions

## How It Works

1. **Agent receives task**: "Create a drawing in Paint with a rectangle and text"
2. **Agent discovers tools**: Queries MCP server for available tools
3. **Agent makes decisions**: Autonomously decides to:
   - Get screen size information
   - Create a drawing with appropriate dimensions
   - Add rectangle and text
4. **MCP server executes**: Tools run and open Paint with the result

## Key Features

✅ **Fully Autonomous** - Agent decides which tools to use and when  
✅ **MCP Protocol** - Demonstrates standard tool communication  
✅ **Real Automation** - Actually opens and controls Paint  
✅ **Agentic Behavior** - AI makes intelligent decisions, not pre-scripted

## Requirements

```bash
pip install anthropic
pip install mcp
pip install fastmcp
pip install Pillow
pip install pyautogui
```

## Setup

1. Set your Anthropic API key:
```powershell
$env:ANTHROPIC_API_KEY = "your-api-key-here"
```

2. Run the agent:
```bash
python agentic_paint.py
```

## What You'll See

The terminal shows:
- Available MCP tools
- Agent's decision-making process
- Tool execution steps
- Results of each action

Paint automatically opens with:
- A centered rectangle
- "Hello MCP!" text inside

## Assignment Demonstration

This project fulfills the assignment requirements by showing:
1. **MCP Server** - Exposes tools for Paint automation
2. **MCP Client/Agent** - AI autonomously uses tools
3. **Agentic Behavior** - Agent decides actions, not manual scripting
4. **Real Automation** - Actual Paint application control
5. **Observable Results** - Visible drawing in Paint

## Video Demo

[Link to video demonstration showing agent automation in action]

## Author

Neeraj MG - Session 4 MCP Assignment

## Date

October 4, 2025
