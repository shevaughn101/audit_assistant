from PIL import Image, ImageDraw, ImageFont
import os

def create_app_icon():
    """Create a professional application icon"""
    
    # Create a new image with gradient background (blue to darker blue)
    width, height = 256, 256
    img = Image.new('RGB', (width, height), color='#1f5496')
    draw = ImageDraw.Draw(img)
    
    # Create a gradient-like effect
    for i in range(height):
        color_value = int(20 + (84 - 20) * (i / height))
        color = f'#{1 * 256**2 + color_value * 256 + 150}'
        draw.line([(0, i), (width, i)], fill='#1f5496')
    
    # Draw a rocket symbol
    # Rocket body
    draw.rectangle([100, 80, 156, 200], fill='#FF6B35', outline='#E55100', width=2)
    
    # Rocket nose
    points = [(128, 50), (110, 80), (146, 80)]
    draw.polygon(points, fill='#FFD700')
    
    # Rocket flame
    flame1 = [(110, 200), (100, 240), (118, 210)]
    draw.polygon(flame1, fill='#FF4500')
    
    flame2 = [(146, 200), (156, 240), (138, 210)]
    draw.polygon(flame2, fill='#FF6347')
    
    # Windows require multiple icon sizes
    # Save as 256x256
    img.save('app_icon.png')
    
    # Convert to ICO format (PyInstaller compatible)
    img.save('app_icon.ico', format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
    
    print("✓ Application icon created successfully!")
    print("  - app_icon.png (256x256)")
    print("  - app_icon.ico (multiple sizes for Windows)")

if __name__ == "__main__":
    create_app_icon()
