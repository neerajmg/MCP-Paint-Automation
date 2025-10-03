# Simple MCP Server for Paint Automation using pyautogui
from mcp.server.fastmcp import FastMCP
from mcp.types import TextContent
import subprocess
import time
import pyautogui
import sys

# Enable pyautogui fail-safe (move mouse to corner to stop)
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5  # Half second pause between actions

# instantiate an MCP server
mcp = FastMCP("PaintAutomation")

@mcp.tool()
def open_paint() -> dict:
    """Open Microsoft Paint"""
    try:
        # Open Paint using subprocess
        subprocess.Popen(['mspaint.exe'])
        time.sleep(2)  # Wait for Paint to open
        
        # Maximize the window
        pyautogui.hotkey('win', 'up')  # Windows key + up arrow maximizes window
        time.sleep(0.5)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text="Paint opened and maximized successfully"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error opening Paint: {str(e)}"
                )
            ]
        }

@mcp.tool()
def draw_rectangle_simple(x1: int, y1: int, x2: int, y2: int) -> dict:
    """Draw a rectangle in Paint by dragging from (x1,y1) to (x2,y2)"""
    try:
        # Use keyboard shortcut Ctrl+U for rectangle tool
        time.sleep(0.5)
        pyautogui.hotkey('ctrl', 'u')
        time.sleep(0.5)
        
        # Now draw the rectangle by dragging
        pyautogui.moveTo(x1, y1)
        time.sleep(0.3)
        pyautogui.mouseDown()
        pyautogui.moveTo(x2, y2, duration=0.5)
        pyautogui.mouseUp()
        time.sleep(0.5)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Rectangle drawn from ({x1},{y1}) to ({x2},{y2})"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error drawing rectangle: {str(e)}"
                )
            ]
        }

@mcp.tool()
def add_text_simple(text: str, x: int, y: int) -> dict:
    """Add text at position (x,y) in Paint"""
    try:
        # Use keyboard shortcut for text tool: 'A' key
        time.sleep(0.5)
        pyautogui.press('a')  # Text tool shortcut
        time.sleep(0.5)
        
        # Click where we want to place the text
        pyautogui.click(x, y)
        time.sleep(0.7)
        
        # Type the text using typewrite which is more reliable
        pyautogui.typewrite(text, interval=0.1)
        time.sleep(0.5)
        
        # Click somewhere else to deselect text box
        pyautogui.click(x + 200, y + 200)
        time.sleep(0.3)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Text '{text}' added at position ({x},{y})"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error adding text: {str(e)}"
                )
            ]
        }

@mcp.tool()
def get_mouse_position() -> dict:
    """Get current mouse position - useful for debugging coordinates"""
    try:
        x, y = pyautogui.position()
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Mouse is at position ({x}, {y})"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error: {str(e)}"
                )
            ]
        }

@mcp.tool()
def get_screen_size() -> dict:
    """Get screen resolution"""
    try:
        width, height = pyautogui.size()
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Screen size is {width}x{height}"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error: {str(e)}"
                )
            ]
        }

if __name__ == "__main__":
    print("STARTING SIMPLE PAINT MCP SERVER")
    if len(sys.argv) > 1 and sys.argv[1] == "dev":
        mcp.run()  # Run without transport for dev server
    else:
        mcp.run(transport="stdio")  # Run with stdio for direct execution
