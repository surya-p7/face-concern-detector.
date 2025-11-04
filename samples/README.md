# Sample Face Images

This directory contains sample face images for testing the Face Concern Detector.

## Setup Instructions

### Option 1: Use Your Own Images (Recommended)

Add your own face images to this directory with the following names:
- `face1.jpg`
- `face2.jpg`
- `face3.jpg`

**Requirements:**
- Images should contain clear, well-lit faces
- Supported formats: JPG, PNG
- Recommended resolution: 400x400 or higher
- Face should be the primary subject in the image

### Option 2: Generate Placeholder Images

Run the setup script from the project root:
```bash
cd ..
python setup_samples.py
```

This will generate:
- Three placeholder face images with simple features
- The pretrained ResNet-18 model weights (model.pth)

**Note:** The placeholder images are simple illustrations. For better results and realistic Grad-CAM visualizations, use actual face photographs.

## Directory Structure

```
samples/
├── README.md          # This file
├── face1.jpg          # First sample image
├── face2.jpg          # Second sample image
├── face3.jpg          # Third sample image
└── outputs/           # Generated Grad-CAM overlays will be saved here
    ├── face1_Acne.jpg
    ├── face1_Dark_Circles.jpg
    ├── face1_Redness_Rosacea.jpg
    ├── face1_Wrinkles.jpg
    └── ... (similar for face2 and face3)
```

## Image Sources

You can obtain test faces from:
- Personal photos (with permission)
- Stock photo websites (check licenses)
- Generated faces from services like thispersondoesnotexist.com
- Public domain facial datasets (with proper attribution)

## Privacy Note

⚠️ **Important:** Ensure you have proper rights and permissions for any images you use. Do not use photos of real people without their consent, especially in public repositories.
