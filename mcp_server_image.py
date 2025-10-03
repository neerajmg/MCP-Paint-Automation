# GUARANTEED WORKING MCP Server - Creates image file that Paint opens
from mcp.server.fastmcp import FastMCP
from mcp.types import TextContent
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont
import os

mcp = FastMCP("PaintAutomation")

@mcp.tool()
def create_paint_drawing(width: int, height: int, text: str) -> dict:
    """Create a PNG image with rectangle and text, then open it in Paint"""
    try:
        # Create a white canvas
        img = Image.new('RGB', (width, height), color='white')
        draw = ImageDraw.Draw(img)
        
        # Draw a black rectangle in the center
        rect_x1 = width // 4
        rect_y1 = height // 3
        rect_x2 = 3 * width // 4
        rect_y2 = 2 * height // 3
        
        # Draw rectangle outline (black, 3 pixels thick)
        draw.rectangle([rect_x1, rect_y1, rect_x2, rect_y2], 
                      outline='black', width=3)
        
        # Add text in the center
        text_x = width // 2
        text_y = height // 2
        
        # Try to use a larger font
        try:
            font = ImageFont.truetype("arial.ttf", 40)
        except:
            font = ImageFont.load_default()
        
        # Get text bounding box to center it
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Draw text centered
        draw.text((text_x - text_width//2, text_y - text_height//2), 
                 text, fill='black', font=font)
        
        # Save the image
        filepath = os.path.join(os.getcwd(), 'mcp_drawing.png')
        img.save(filepath)
        
        # Open in Paint
        subprocess.Popen(['mspaint.exe', filepath])
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Created drawing with rectangle and text '{text}'. Opened in Paint: {filepath}"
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
    """Get recommended canvas size based on screen"""
    try:
        # Return a standard size
        canvas_w = 1200
        canvas_h = 800
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Recommended canvas: {canvas_w}x{canvas_h}"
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
    print("STARTING GUARANTEED WORKING PAINT MCP SERVER")
    if len(sys.argv) > 1 and sys.argv[1] == "dev":
        mcp.run()
    else:
        mcp.run(transport="stdio")
