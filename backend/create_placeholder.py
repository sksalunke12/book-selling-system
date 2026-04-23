from PIL import Image, ImageDraw, ImageFont
import os

def create_global_placeholder():
    print("Creating global placeholder image...")
    static_dir = os.path.join(os.getcwd(), "static", "images")
    if not os.path.exists(static_dir):
        os.makedirs(static_dir)
        
    width, height = 400, 600
    # A elegant dark blue background
    img = Image.new('RGB', (width, height), color='#2C3E50')
    draw = ImageDraw.Draw(img)
    
    # Gold border
    border = 20
    draw.rectangle([border, border, width-border, height-border], outline='#D4AF37', width=10)
    
    # Simple Book Icon in center
    icon_w, icon_h = 100, 140
    cx, cy = width//2, height//2
    draw.rectangle([cx-icon_w//2, cy-icon_h//2, cx+icon_w//2, cy+icon_h//2], fill='#D4AF37')
    draw.rectangle([cx-icon_w//2 + 5, cy-icon_h//2 + 5, cx+icon_w//2 - 5, cy+icon_h//2 - 5], fill='#2C3E50')
    
    # Text
    draw.text((width//2 - 90, height - 100), "No Cover Available", fill='#ECF0F1')
    draw.text((width//2 - 60, height - 80), "Pustak Bhandar", fill='#D4AF37')
    
    img.save(os.path.join(static_dir, "placeholder.jpg"), "JPEG")
    print("Placeholder created at static/images/placeholder.jpg")

if __name__ == "__main__":
    create_global_placeholder()
