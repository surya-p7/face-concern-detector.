# 🚀 Quick Start Guide

Get up and running with the Face Concern Detector in 5 minutes!

## Prerequisites

- Python 3.7 or higher
- pip package manager
- Jupyter Notebook

## Step-by-Step Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install all required packages:
- PyTorch and torchvision
- OpenCV for image processing
- MTCNN for face detection
- torchcam for Grad-CAM
- Matplotlib, NumPy, Pillow

**Note:** Installation may take a few minutes as PyTorch is a large package.

### 2. Prepare Sample Images

You have two options:

#### Option A: Add Your Own Images (Recommended)
Place 3 face images in the `samples/` directory named:
- `face1.jpg`
- `face2.jpg`
- `face3.jpg`
- `face4.jpg`

#### Option B: Generate Placeholder Images
```bash
python setup_samples.py
```

This script will:
- Create 3 placeholder face images
- Download and save pretrained ResNet-18 weights (model.pth)

### 3. Run the Notebook

```bash
jupyter notebook face_scanner_demo.ipynb
```

Or if you prefer JupyterLab:
```bash
jupyter lab face_scanner_demo.ipynb
```

### 4. Execute All Cells

In the Jupyter interface:
- Click **Cell → Run All**
- Or press **Shift + Enter** to run cells one by one

The notebook will:
1. ✅ Load and initialize the model
2. ✅ Process each face image
3. ✅ Generate Grad-CAM heatmaps
4. ✅ Display visualizations
5. ✅ Save overlays to `samples/outputs/`

## Expected Output

For each image, you'll see:
- Original face image
- 4 Grad-CAM overlays (one per concern)
- Confidence scores printed below:

```
========================================
  Facial Concern Analysis Results
========================================
Acne                :  73.5%
Dark Circles        :  48.1%
Redness/Rosacea     :  61.2%
Wrinkles            :  55.0%
========================================
```

## Troubleshooting

### Issue: "No module named 'torch'"
**Solution:** Install dependencies first:
```bash
pip install -r requirements.txt
```

### Issue: "No face detected in image"
**Solution:** 
- Ensure the image contains a clear, visible face
- Try a different image with better lighting
- Face should be the primary subject

### Issue: "CUDA out of memory"
**Solution:** The notebook automatically uses CPU if GPU is unavailable. This is fine for demo purposes.

### Issue: "Jupyter not found"
**Solution:** Install Jupyter:
```bash
pip install jupyter
```

## Next Steps

1. **Experiment**: Try different face images
2. **Analyze**: Examine which facial regions light up for each concern
3. **Understand**: Read through the code comments to learn the pipeline
4. **Extend**: Modify the code to add new concerns or change visualizations

## For Production Use

This demo uses a pretrained ImageNet model with fixed indices. For real-world applications:

1. Collect a labeled dataset of facial concerns
2. Fine-tune or train a custom model
3. Implement proper evaluation metrics
4. Add data augmentation and validation splits
5. Deploy with appropriate safety checks

## Getting Help

- Read the main [README.md](README.md) for detailed documentation
- Check the [samples/README.md](samples/README.md) for image guidelines
- Review the notebook comments for implementation details

## Project Structure

```
face-concern-detector/
├── face_scanner_demo.ipynb    # Main notebook (START HERE)
├── requirements.txt            # Python dependencies
├── README.md                   # Full documentation
├── QUICKSTART.md              # This file
├── setup_samples.py           # Script to generate samples
├── model.pth                  # Model weights (generated)
└── samples/
    ├── README.md              # Image guidelines
    ├── face1.jpg              # Sample image 1
    ├── face2.jpg              # Sample image 2
    ├── face3.jpg              # Sample image 3
    └── outputs/               # Generated overlays
```

---

**Ready to start?** Run `jupyter notebook face_scanner_demo.ipynb` and explore! 🎉
