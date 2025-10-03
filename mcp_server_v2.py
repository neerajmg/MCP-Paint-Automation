# Better MCP Server for Paint - Using more reliable methods
from mcp.server.fastmcp import FastMCP
from mcp.types import TextContent
import subprocess
import time
import pyautogui
import sys

# Configure pyautogui
pyautogui.FAILSAFE = False  # Disable fail-safe for demo
pyautogui.PAUSE = 0.3

# instantiate an MCP server
mcp = FastMCP("PaintAutomation")

# Store Paint window info
paint_info = {"opened": False}

@mcp.tool()
def open_paint() -> dict:
    """Open Microsoft Paint"""
    global paint_info
    try:
        # Open Paint using subprocess
        subprocess.Popen(['mspaint.exe'])
        time.sleep(2.5)
        
        # Maximize the window
        pyautogui.hotkey('win', 'up')
        time.sleep(1)
        
        # Click on canvas to ensure focus
        width, height = pyautogui.size()
        pyautogui.click(width // 2, height // 2)
        time.sleep(0.3)
        
        paint_info["opened"] = True
        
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
def draw_rectangle_improved(x1: int, y1: int, x2: int, y2: int) -> dict:
    """Draw a rectangle in Paint - More reliable version"""
    try:
        # Method 1: Try using Home tab > Shapes > Rectangle menu navigation
        time.sleep(0.5)
        
        # Press Alt to activate ribbon
        pyautogui.press('alt')
        time.sleep(0.3)
        
        # Press H for Home tab (usually already selected)
        pyautogui.press('h')
        time.sleep(0.3)
        
        # Press S for Shapes
        pyautogui.press('s')
        time.sleep(0.3)
        
        # Press R for Rectangle
        pyautogui.press('r')
        time.sleep(0.5)
        
        # Now draw the rectangle by dragging
        pyautogui.moveTo(x1, y1, duration=0.3)
        time.sleep(0.3)
        pyautogui.mouseDown()
        time.sleep(0.1)
        pyautogui.moveTo(x2, y2, duration=0.5)
        time.sleep(0.1)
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
def draw_rectangle_with_outline(x1: int, y1: int, width: int, height: int) -> dict:
    """Draw a rectangle using outline option - Alternative method"""
    try:
        # Select Shapes > Rectangle with outline
        time.sleep(0.5)
        
        # Click on Shapes in ribbon (approximate location)
        screen_width, screen_height = pyautogui.size()
        
        # Shapes button is typically around 1/20 from left edge on a maximized window
        shapes_x = screen_width // 20
        shapes_y = 90  # Approximate ribbon height
        
        pyautogui.click(shapes_x, shapes_y)
        time.sleep(0.3)
        
        # Rectangle should be in the dropdown - click it
        pyautogui.click(shapes_x, shapes_y + 30)
        time.sleep(0.5)
        
        # Calculate end point
        x2 = x1 + width
        y2 = y1 + height
        
        # Draw rectangle
        pyautogui.moveTo(x1, y1, duration=0.3)
        time.sleep(0.2)
        pyautogui.mouseDown()
        pyautogui.moveTo(x2, y2, duration=0.5)
        pyautogui.mouseUp()
        time.sleep(0.5)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Rectangle drawn at ({x1},{y1}) with size {width}x{height}"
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
def add_text_improved(text: str, x: int, y: int) -> dict:
    """Add text at position (x,y) in Paint - Improved version"""
    try:
        # Use Alt menu navigation for text tool
        time.sleep(0.5)
        
        # Press Alt to activate ribbon
        pyautogui.press('alt')
        time.sleep(0.3)
        
        # Press H for Home tab
        pyautogui.press('h')
        time.sleep(0.3)
        
        # Press X for Text tool
        pyautogui.press('x')
        time.sleep(0.5)
        
        # Click where we want to place the text
        pyautogui.click(x, y)
        time.sleep(0.8)
        
        # Type the text
        for char in text:
            pyautogui.press(char.lower() if char.isalpha() else char)
            time.sleep(0.05)
        
        time.sleep(0.5)
        
        # Press Escape to deselect
        pyautogui.press('esc')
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
    print("STARTING IMPROVED PAINT MCP SERVER")
    if len(sys.argv) > 1 and sys.argv[1] == "dev":
        mcp.run()
    else:
        mcp.run(transport="stdio")
