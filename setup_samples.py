"""
Setup script to generate placeholder sample images and model weights.
Run this script once to set up the project with sample data.
"""

import numpy as np
from PIL import Image, ImageDraw, ImageFont
import torch
from torchvision import models
import os

def create_placeholder_image(filename, text, size=(400, 400)):
    """
    Create a placeholder image with text.
    
    Args:
        filename: Output filename
        text: Text to display on image
        size: Image dimensions (width, height)
    """
    # Create a gradient background (simulating a face-like tone)
    img = Image.new('RGB', size, color='#FFE0BD')
    draw = ImageDraw.Draw(img)
    
    # Add a simple oval shape to simulate face (beige/skin tone)
    oval_bbox = [size[0]//6, size[1]//6, 5*size[0]//6, 5*size[1]//6]
    draw.ellipse(oval_bbox, fill='#F5DEB3', outline='#D2B48C', width=3)
    
    # Add eyes (simple circles)
    eye_y = size[1]//3
    left_eye = [size[0]//3 - 15, eye_y - 15, size[0]//3 + 15, eye_y + 15]
    right_eye = [2*size[0]//3 - 15, eye_y - 15, 2*size[0]//3 + 15, eye_y + 15]
    draw.ellipse(left_eye, fill='#8B4513', outline='#000000', width=2)
    draw.ellipse(right_eye, fill='#8B4513', outline='#000000', width=2)
    
    # Add nose (simple triangle)
    nose_points = [
        (size[0]//2, size[1]//2),
        (size[0]//2 - 10, size[1]//2 + 25),
        (size[0]//2 + 10, size[1]//2 + 25)
    ]
    draw.polygon(nose_points, fill='#D2B48C', outline='#C0A080', width=1)
    
    # Add mouth (simple arc)
    mouth_bbox = [size[0]//3, 2*size[1]//3, 2*size[0]//3, 2*size[1]//3 + 30]
    draw.arc(mouth_bbox, start=0, end=180, fill='#8B4513', width=3)
    
    # Add text label at bottom
    try:
        # Try to use a default font, fall back to basic if not available
        font = ImageFont.truetype("arial.ttf", 24)
    except:
        font = ImageFont.load_default()
    
    text_bbox = draw.textbbox((0, 0), text, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    text_position = ((size[0] - text_width) // 2, size[1] - 50)
    
    # Draw text with background
    padding = 10
    draw.rectangle(
        [text_position[0] - padding, text_position[1] - padding,
         text_position[0] + text_width + padding, text_position[1] + text_height + padding],
        fill='white',
        outline='black',
        width=2
    )
    draw.text(text_position, text, fill='black', font=font)
    
    # Save image
    img.save(filename)
    print(f"Created: {filename}")

def generate_sample_images():
    """Generate placeholder sample face images."""
    # Create samples directory if it doesn't exist
    os.makedirs('samples', exist_ok=True)
    os.makedirs('samples/outputs', exist_ok=True)
    
    # Create three sample images
    create_placeholder_image('samples/face1.jpg', 'Sample Face 1', (400, 400))
    create_placeholder_image('samples/face2.jpg', 'Sample Face 2', (450, 450))
    create_placeholder_image('samples/face3.jpg', 'Sample Face 3', (380, 380))
    
    print("\n✅ Sample images created successfully!")
    print("Location: samples/")

def generate_model_weights():
    """Generate and save pretrained ResNet-18 model weights."""
    print("\nGenerating model weights...")
    
    # Load pretrained ResNet-18
    model = models.resnet18(pretrained=True)
    
    # Save model weights
    torch.save(model.state_dict(), 'model.pth')
    
    print("✅ Model weights saved successfully!")
    print("Location: model.pth")
    
    # Get file size
    size_mb = os.path.getsize('model.pth') / (1024 * 1024)
    print(f"File size: {size_mb:.2f} MB")

if __name__ == "__main__":
    print("="*60)
    print("Face Concern Detector - Setup Script")
    print("="*60)
    print("\nThis script will generate:")
    print("1. Three placeholder sample face images")
    print("2. Pretrained ResNet-18 model weights (model.pth)")
    print("\n" + "="*60 + "\n")
    
    # Generate sample images
    generate_sample_images()
    
    # Generate model weights
    generate_model_weights()
    
    print("\n" + "="*60)
    print("✅ Setup complete!")
    print("="*60)
    print("\nYou can now run the Jupyter notebook:")
    print("  jupyter notebook face_scanner_demo.ipynb")
    print("\nNote: For better results, replace the sample images")
    print("      in samples/ with real face photos.")
