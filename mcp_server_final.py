# Final Working MCP Server for Paint - Direct screenshot-based approach
from mcp.server.fastmcp import FastMCP
from mcp.types import TextContent
import subprocess
import time
import pyautogui
import sys
from PIL import Image
import io

# Configure pyautogui
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.4

mcp = FastMCP("PaintAutomation")

paint_info = {"opened": False, "window_region": None}

@mcp.tool()
def open_paint() -> dict:
    """Open Microsoft Paint"""
    global paint_info
    try:
        subprocess.Popen(['mspaint.exe'])
        time.sleep(3)
        
        # Maximize
        pyautogui.hotkey('win', 'up')
        time.sleep(1)
        
        # Get screen size for reference
        width, height = pyautogui.size()
        
        # Click in center to focus
        pyautogui.click(width // 2, height // 2)
        time.sleep(0.5)
        
        paint_info["opened"] = True
        paint_info["screen_size"] = (width, height)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Paint opened successfully. Screen: {width}x{height}"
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
def select_rectangle_tool() -> dict:
    """Select the rectangle tool by clicking directly on Paint's ribbon"""
    try:
        width, height = pyautogui.size()
        
        # In Paint, Shapes button is typically at these relative positions
        # For a maximized window on modern Paint
        # Let's click at multiple locations to ensure we hit it
        
        time.sleep(0.5)
        
        # First, try the Shapes dropdown (usually around x=65-75, y=90-100)
        # We'll click relative to screen width
        shapes_x = int(width * 0.03)  # About 3% from left edge
        shapes_y = 95
        
        print(f"Clicking Shapes button at ({shapes_x}, {shapes_y})")
        pyautogui.click(shapes_x, shapes_y)
        time.sleep(0.5)
        
        # Now click on Rectangle in the dropdown
        # Rectangle is typically the first shape
        rect_x = shapes_x + 5
        rect_y = shapes_y + 35
        
        print(f"Clicking Rectangle at ({rect_x}, {rect_y})")
        pyautogui.click(rect_x, rect_y)
        time.sleep(0.5)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text="Rectangle tool selected"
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
def draw_shape(x1: int, y1: int, x2: int, y2: int) -> dict:
    """Draw by dragging from (x1,y1) to (x2,y2) with current tool"""
    try:
        time.sleep(0.5)
        
        # Move to start position
        pyautogui.moveTo(x1, y1, duration=0.3)
        time.sleep(0.2)
        
        # Hold down mouse and drag
        pyautogui.mouseDown()
        time.sleep(0.1)
        
        # Drag to end position
        pyautogui.moveTo(x2, y2, duration=0.6)
        time.sleep(0.1)
        
        # Release mouse
        pyautogui.mouseUp()
        time.sleep(0.5)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Shape drawn from ({x1},{y1}) to ({x2},{y2})"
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
def select_text_tool() -> dict:
    """Select the text tool"""
    try:
        width, height = pyautogui.size()
        time.sleep(0.5)
        
        # Text tool is usually around x=180-200 in the ribbon
        text_x = int(width * 0.075)  # About 7.5% from left
        text_y = 95
        
        print(f"Clicking Text tool at ({text_x}, {text_y})")
        pyautogui.click(text_x, text_y)
        time.sleep(0.5)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text="Text tool selected"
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
def type_text(text: str, x: int, y: int) -> dict:
    """Click at position and type text"""
    try:
        time.sleep(0.5)
        
        # Click to place text box
        pyautogui.click(x, y)
        time.sleep(0.8)
        
        # Type the text character by character
        for char in text:
            if char == ' ':
                pyautogui.press('space')
            else:
                pyautogui.press(char)
            time.sleep(0.08)
        
        time.sleep(0.5)
        
        # Click away to deselect
        pyautogui.click(x + 100, y + 100)
        time.sleep(0.3)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Typed '{text}' at ({x},{y})"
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
    print("STARTING FINAL PAINT MCP SERVER")
    if len(sys.argv) > 1 and sys.argv[1] == "dev":
        mcp.run()
    else:
        mcp.run(transport="stdio")
