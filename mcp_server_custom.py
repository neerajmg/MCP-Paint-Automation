# Working MCP Server with YOUR Paint button coordinates
from mcp.server.fastmcp import FastMCP
from mcp.types import TextContent
import subprocess
import time
import pyautogui
import sys

# YOUR Paint button coordinates
SHAPES_BUTTON = (801, 127)
RECTANGLE_OPTION = (801, 127)  # In dropdown
TEXT_BUTTON = (508, 145)

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.3

mcp = FastMCP("PaintAutomation")

def ensure_paint_focused():
    """Make absolutely sure Paint window is focused"""
    # Use Alt+Tab might switch to wrong window, so click on Paint's title bar area instead
    # Title bar is usually at top center
    width, height = pyautogui.size()
    title_bar_x = width // 2
    title_bar_y = 30  # Title bar height
    
    pyautogui.click(title_bar_x, title_bar_y)
    time.sleep(0.2)
    pyautogui.click(title_bar_x, title_bar_y)
    time.sleep(0.3)

@mcp.tool()
def open_paint() -> dict:
    """Open Microsoft Paint and maximize it"""
    try:
        subprocess.Popen(['mspaint.exe'])
        time.sleep(3)
        
        # Maximize multiple times to ensure it works
        pyautogui.hotkey('win', 'up')
        time.sleep(0.5)
        pyautogui.hotkey('win', 'up')
        time.sleep(1)
        
        # Click center multiple times to ensure focus
        width, height = pyautogui.size()
        center_x = width // 2
        center_y = height // 2
        
        for _ in range(3):
            pyautogui.click(center_x, center_y)
            time.sleep(0.3)
        
        time.sleep(0.5)
        
        return {
            "content": [TextContent(type="text", text="Paint opened successfully")]
        }
    except Exception as e:
        return {
            "content": [TextContent(type="text", text=f"Error: {str(e)}")]
        }

@mcp.tool()
def draw_rectangle_at_coordinates(x1: int, y1: int, x2: int, y2: int) -> dict:
    """Select rectangle tool and draw from (x1,y1) to (x2,y2)"""
    try:
        # ENSURE Paint has focus before doing anything
        time.sleep(0.5)
        ensure_paint_focused()
        
        # Click Shapes button
        print(f"Clicking Shapes at {SHAPES_BUTTON}")
        pyautogui.click(SHAPES_BUTTON[0], SHAPES_BUTTON[1])
        time.sleep(0.4)
        
        # Click Rectangle in dropdown (move down from shapes button)
        rect_x = SHAPES_BUTTON[0]
        rect_y = SHAPES_BUTTON[1] + 35  # Rectangle is usually ~35 pixels below
        print(f"Clicking Rectangle at ({rect_x}, {rect_y})")
        pyautogui.click(rect_x, rect_y)
        time.sleep(0.5)
        
        # Draw rectangle
        print(f"Drawing from ({x1},{y1}) to ({x2},{y2})")
        pyautogui.moveTo(x1, y1, duration=0.3)
        time.sleep(0.2)
        pyautogui.mouseDown()
        time.sleep(0.1)
        pyautogui.moveTo(x2, y2, duration=0.5)
        time.sleep(0.1)
        pyautogui.mouseUp()
        time.sleep(0.5)
        
        return {
            "content": [TextContent(type="text", text=f"Rectangle drawn from ({x1},{y1}) to ({x2},{y2})")]
        }
    except Exception as e:
        return {
            "content": [TextContent(type="text", text=f"Error: {str(e)}")]
        }

@mcp.tool()
def add_text_at_position(text: str, x: int, y: int) -> dict:
    """Select text tool and type text at position (x,y)"""
    try:
        # ENSURE Paint has focus
        time.sleep(0.5)
        ensure_paint_focused()
        
        # Click Text button  
        print(f"Clicking Text button at {TEXT_BUTTON}")
        pyautogui.click(TEXT_BUTTON[0], TEXT_BUTTON[1])
        time.sleep(0.5)
        
        # Click where to place text
        print(f"Clicking at ({x},{y}) to place text")
        pyautogui.click(x, y)
        time.sleep(0.8)
        
        # Type text character by character
        print(f"Typing: {text}")
        for char in text:
            if char == ' ':
                pyautogui.press('space')
            elif char == '!':
                pyautogui.press('1', _pause=False)
                pyautogui.keyUp('shift')
            else:
                pyautogui.press(char)
            time.sleep(0.05)
        
        time.sleep(0.5)
        
        # Click away to finish
        pyautogui.press('esc')
        time.sleep(0.3)
        
        return {
            "content": [TextContent(type="text", text=f"Text '{text}' added at ({x},{y})")]
        }
    except Exception as e:
        return {
            "content": [TextContent(type="text", text=f"Error: {str(e)}")]
        }

@mcp.tool()
def get_screen_info() -> dict:
    """Get screen size information"""
    try:
        width, height = pyautogui.size()
        center_x = width // 2
        center_y = height // 2
        return {
            "content": [TextContent(
                type="text",
                text=f"Screen: {width}x{height}, Center: ({center_x},{center_y})"
            )]
        }
    except Exception as e:
        return {
            "content": [TextContent(type="text", text=f"Error: {str(e)}")]
        }

if __name__ == "__main__":
    print("STARTING PAINT MCP SERVER WITH CUSTOM COORDINATES")
    if len(sys.argv) > 1 and sys.argv[1] == "dev":
        mcp.run()
    else:
        mcp.run(transport="stdio")
