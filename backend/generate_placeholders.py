from PIL import Image, ImageDraw, ImageFont
import os

def generate_placeholders():
    print("Generating placeholder book covers...")
    
    static_dir = os.path.join(os.getcwd(), "static", "images")
    if not os.path.exists(static_dir):
        os.makedirs(static_dir)

    # 5 different styles (colors & patterns)
    styles = [
        {"bg": "#FF9933", "accent": "#FFFFFF", "text": "Marathi Sahitya"}, # Saffron
        {"bg": "#138808", "accent": "#FFFFFF", "text": "Marathi Sahitya"}, # Green
        {"bg": "#000080", "accent": "#FF9933", "text": "Marathi Sahitya"}, # Navy
        {"bg": "#E74C3C", "accent": "#F8F9FA", "text": "Marathi Sahitya"}, # Red
        {"bg": "#2C3E50", "accent": "#138808", "text": "Marathi Sahitya"}  # Dark Blue
    ]

    width, height = 400, 600

    for i, style in enumerate(styles, 1):
        filename = f"marathi_placeholder_{i}.jpg"
        filepath = os.path.join(static_dir, filename)
        
        # Create image
        img = Image.new('RGB', (width, height), color=style['bg'])
        draw = ImageDraw.Draw(img)
        
        # Add a "Frame" or border
        border_width = 15
        draw.rectangle([border_width, border_width, width-border_width, height-border_width], outline=style['accent'], width=5)
        
        # Add some "Classic" decoration (geometric stripes)
        for j in range(5):
            y_pos = 50 + j * 10
            draw.line([30, y_pos, width-30, y_pos], fill=style['accent'], width=2)
            
        # Draw a book icon (simple rectangle)
        draw.rectangle([100, 200, 300, 400], fill=style['accent'])
        draw.rectangle([110, 210, 290, 390], fill=style['bg'])
        
        # Add labels (using default font as we can't guarantee custom font presence)
        try:
            # We skip specific font loading to stay robust
            pass
        except:
            pass
            
        # Text at bottom
        draw.text((width//2 - 50, height - 100), style['text'], fill=style['accent'])
        
        img.save(filepath, "JPEG")
        print(f"  Created: {filename}")

if __name__ == "__main__":
    generate_placeholders()
