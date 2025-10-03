"""
Manual Paint Test - This will help us see what happens step by step
Run this and watch Paint carefully to see where clicks happen
"""
import pyautogui
import subprocess
import time

print("🎨 Starting Paint Automation Test...")
print("⚠️  DON'T MOVE YOUR MOUSE during the test!\n")

# Get screen info
width, height = pyautogui.size()
print(f"📺 Screen size: {width}x{height}")

# Calculate better coordinates for center of screen
center_x = width // 2
center_y = height // 2

# Rectangle coordinates (larger and more centered)
rect_x1 = center_x - 200
rect_y1 = center_y - 100
rect_x2 = center_x + 200
rect_y2 = center_y + 100

# Text position (inside rectangle)
text_x = center_x - 150
text_y = center_y - 50

print(f"📍 Will draw rectangle from ({rect_x1},{rect_y1}) to ({rect_x2},{rect_y2})")
print(f"📍 Will add text at ({text_x},{text_y})")
print("\n⏳ Waiting 3 seconds... Get ready!\n")
time.sleep(3)

# Step 1: Open Paint
print("1️⃣  Opening Paint...")
subprocess.Popen(['mspaint.exe'])
time.sleep(3)

# Step 2: Maximize window
print("2️⃣  Maximizing Paint window...")
pyautogui.hotkey('win', 'up')
time.sleep(1)

# Step 3: Click on canvas to make sure it's focused
print("3️⃣  Clicking on canvas...")
pyautogui.click(center_x, center_y)
time.sleep(0.5)

# Step 4: Select Rectangle tool using keyboard shortcut
print("4️⃣  Pressing Ctrl+U for rectangle tool...")
pyautogui.hotkey('ctrl', 'u')
time.sleep(0.5)

# Step 5: Draw rectangle
print(f"5️⃣  Drawing rectangle from ({rect_x1},{rect_y1}) to ({rect_x2},{rect_y2})...")
pyautogui.moveTo(rect_x1, rect_y1)
time.sleep(0.3)
print(f"   Mouse at: {pyautogui.position()}")
pyautogui.mouseDown()
time.sleep(0.2)
pyautogui.moveTo(rect_x2, rect_y2, duration=0.5)
print(f"   Mouse at: {pyautogui.position()}")
pyautogui.mouseUp()
time.sleep(1)

# Step 6: Select text tool
print("6️⃣  Pressing 'A' for text tool...")
pyautogui.press('a')
time.sleep(0.5)

# Step 7: Click where to place text
print(f"7️⃣  Clicking at ({text_x},{text_y}) to place text...")
pyautogui.click(text_x, text_y)
time.sleep(0.5)

# Step 8: Type text
print("8️⃣  Typing 'Hello MCP!'...")
pyautogui.typewrite('Hello MCP!', interval=0.1)
time.sleep(0.5)

# Step 9: Click away to deselect
print("9️⃣  Clicking away to finish...")
pyautogui.click(center_x, center_y + 200)
time.sleep(0.5)

print("\n✅ Done! Check Paint to see the result!")
print("If nothing appeared, the coordinates might be outside the canvas.")
print("Current mouse position:", pyautogui.position())
