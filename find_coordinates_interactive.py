"""
Manual coordinate finder - Run this to find Paint's button locations
"""
import pyautogui
import time
import subprocess

print("=" * 70)
print("PAINT BUTTON COORDINATE FINDER")
print("=" * 70)
print("\nThis will help us find the exact button positions on YOUR Paint.")
print("\nSteps:")
print("1. Paint will open in 3 seconds")
print("2. After it opens, hover your mouse over the SHAPES button")
print("3. Press SPACE BAR to record that position")
print("4. Then hover over the RECTANGLE in the dropdown")
print("5. Press SPACE BAR again")
print("6. Then hover over the TEXT (A) button")  
print("7. Press SPACE BAR one more time")
print("8. Press Q to finish")
print("=" * 70)

input("\nPress ENTER to start...")

# Open Paint
subprocess.Popen(['mspaint.exe'])
time.sleep(2)
pyautogui.hotkey('win', 'up')
time.sleep(1)

width, height = pyautogui.size()
print(f"\n📺 Screen size: {width}x{height}")

try:
    import keyboard
    
    positions = []
    labels = ["Shapes button", "Rectangle shape", "Text button"]
    current = 0
    
    print("\n" + "=" * 70)
    print(f"NOW: Hover mouse over '{labels[current]}' and press SPACE")
    print("=" * 70)
    
    while current < len(labels):
        if keyboard.is_pressed('q'):
            break
        if keyboard.is_pressed('space'):
            x, y = pyautogui.position()
            positions.append((x, y))
            print(f"✅ Recorded {labels[current]}: ({x}, {y})")
            current += 1
            if current < len(labels):
                print(f"\nNow hover over '{labels[current]}' and press SPACE")
            time.sleep(0.5)
        
        # Show current position
        x, y = pyautogui.position()
        print(f"Current position: ({x:4d}, {y:4d})", end='\r')
        time.sleep(0.1)
    
    print("\n\n" + "=" * 70)
    print("RESULTS - Copy these coordinates:")
    print("=" * 70)
    if len(positions) >= 1:
        print(f"SHAPES_BUTTON = ({positions[0][0]}, {positions[0][1]})")
    if len(positions) >= 2:
        print(f"RECTANGLE_OPTION = ({positions[1][0]}, {positions[1][1]})")
    if len(positions) >= 3:
        print(f"TEXT_BUTTON = ({positions[2][0]}, {positions[2][1]})")
    print("=" * 70)
    
except ImportError:
    print("\n⚠️ 'keyboard' module not found.")
    print("Installing it now...")
    import subprocess
    subprocess.run(['pip', 'install', 'keyboard'])
    print("\nPlease run this script again!")
