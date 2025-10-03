"""
Mouse Position Tracker - Move your mouse over Paint's interface
and we'll log the coordinates to find the exact location of buttons
"""
import pyautogui
import time

print("🖱️  MOUSE POSITION TRACKER")
print("=" * 60)
print("Instructions:")
print("1. Open Paint manually (don't maximize yet)")
print("2. Move your mouse over these buttons and press SPACE:")
print("   - The 'Shapes' button on the Home tab")
print("   - The 'Rectangle' shape in the dropdown")
print("   - The canvas area")
print("3. Press 'q' to quit")
print("=" * 60)
print("\nStarting in 3 seconds...\n")
time.sleep(3)

print("Ready! Move mouse and press SPACE to record position, 'q' to quit\n")

positions = []
try:
    import keyboard
    has_keyboard = True
except:
    has_keyboard = False
    print("Note: Install keyboard module for better tracking")
    print("Running simple 10-second tracker instead...\n")
    
    for i in range(20):
        x, y = pyautogui.position()
        print(f"Position {i+1}: ({x}, {y})")
        time.sleep(0.5)
    
    print("\nDone! Use these coordinates in your code.")
    exit()

while True:
    if keyboard.is_pressed('q'):
        break
    if keyboard.is_pressed('space'):
        x, y = pyautogui.position()
        positions.append((x, y))
        print(f"✅ Recorded position: ({x}, {y})")
        time.sleep(0.3)  # Debounce
    time.sleep(0.1)

print("\n" + "=" * 60)
print("RECORDED POSITIONS:")
for i, (x, y) in enumerate(positions, 1):
    print(f"{i}. ({x}, {y})")
print("=" * 60)
