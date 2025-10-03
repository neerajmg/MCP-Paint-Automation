"""
Interactive Paint Button Finder
This will help us find the EXACT coordinates for YOUR Paint version
"""
import pyautogui
import time

print("🎨 PAINT BUTTON FINDER")
print("=" * 70)
print("Instructions:")
print("1. This will open Paint")
print("2. DON'T CLOSE Paint - keep it open")
print("3. After Paint opens, manually hover your mouse over:")
print("   - The 'Shapes' button (Home tab)")
print("   - Wait and we'll show you the coordinates")
print("=" * 70)
print("\nStarting in 3 seconds...\n")
time.sleep(3)

# Open Paint
import subprocess
subprocess.Popen(['mspaint.exe'])
time.sleep(3)

# Maximize
pyautogui.hotkey('win', 'up')
time.sleep(1)

width, height = pyautogui.size()
print(f"\n📺 Your screen: {width}x{height}")
print("\n" + "=" * 70)
print("NOW: Slowly move your mouse over Paint's interface")
print("We'll track positions for 15 seconds")
print("Note the coordinates when you're over the Shapes button!")
print("=" * 70)
print("\nStarting tracking NOW...\n")

for i in range(30):
    x, y = pyautogui.position()
    print(f"Second {i+1:2d}: Mouse at ({x:4d}, {y:4d})", end='\r')
    time.sleep(0.5)

print("\n\n" + "=" * 70)
print("✅ Done! Now tell me:")
print("1. What were the coordinates when hovering over Shapes button?")
print("2. What were the coordinates when hovering over Text button?")
print("=" * 70)
