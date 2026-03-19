from PIL import Image, ImageDraw, ImageFont
import os

os.makedirs('icons', exist_ok=True)

def make_icon(size):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Background rounded rect
    margin = int(size * 0.05)
    draw.rounded_rectangle([margin, margin, size-margin, size-margin], 
                           radius=int(size*0.22), fill='#0a0a0f')
    
    # Gradient-like purple circle
    cx, cy = size//2, size//2
    r = int(size * 0.32)
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill='#7c6aff')
    
    # Letter S
    font_size = int(size * 0.38)
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', font_size)
    except:
        font = ImageFont.load_default()
    
    text = 'S'
    bbox = draw.textbbox((0,0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = (size - tw) // 2 - bbox[0]
    ty = (size - th) // 2 - bbox[1]
    draw.text((tx, ty), text, fill='white', font=font)
    
    return img

for sz in [192, 512]:
    icon = make_icon(sz)
    icon.save(f'icons/icon-{sz}.png')
    print(f'Created icon-{sz}.png')

print('Icons generated!')
