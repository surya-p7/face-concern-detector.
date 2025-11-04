# 🔍 Face Concern Detector

An end-to-end explainable AI pipeline for facial concern detection using pretrained deep learning models and Grad-CAM visualization.

## 📋 Project Overview

This project demonstrates a complete visual AI demo that analyzes facial images and identifies potential skin concerns with confidence scores. The system detects and quantifies four key facial concerns:

1. **Acne** - Skin breakouts and blemishes
2. **Dark Circles** - Under-eye discoloration
3. **Redness / Rosacea** - Facial redness and inflammation
4. **Wrinkles** - Signs of aging and fine lines

## 🎯 Objective

Build an end-to-end facial concern detection pipeline that:
- Accepts face images as input
- Returns confidence scores (0-100%) for each concern
- Provides visual explainability through Grad-CAM heatmap overlays
- Demonstrates a production-ready AI workflow

## ✨ Key Features

- **Face Detection**: Automatic face detection and cropping using MTCNN
- **Deep Learning**: Leverages pretrained ResNet-18 architecture
- **Explainable AI**: Grad-CAM visualizations show which facial regions contribute to predictions
- **User-Friendly**: Clean Jupyter notebook interface with visual outputs
- **Modular Design**: Well-structured, reusable code components

## 🛠️ Tools & Frameworks

- **PyTorch** - Deep learning framework
- **torchvision** - Pretrained models and transformations
- **MTCNN** - Multi-task Cascaded Convolutional Networks for face detection
- **torchcam** - Grad-CAM implementation for model interpretability
- **OpenCV** - Image processing and overlay generation
- **Matplotlib** - Visualization and plotting
- **NumPy** - Numerical operations
- **Pillow** - Image manipulation

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup Instructions

1. Clone this repository:
```bash
git clone https://github.com/surya-p7/face-concern-detector.git
cd face-concern-detector
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## 🚀 How to Run the Notebook

1. Ensure all dependencies are installed (see Installation section)

2. Launch Jupyter Notebook:
```bash
jupyter notebook face_scanner_demo.ipynb
```

3. Run all cells sequentially from top to bottom (Cell → Run All)

4. The notebook will:
   - Load the pretrained model
   - Process sample face images
   - Generate Grad-CAM visualizations
   - Display confidence scores for each concern

## 📁 Repository Structure

```
face-concern-detector/
│
├── face_scanner_demo.ipynb    # Main Jupyter notebook (core deliverable)
├── model.pth                   # Saved pretrained ResNet-18 weights
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── samples/                    # Sample face images
│   ├── face1.jpg
│   ├── face2.jpg
│   ├── face3.jpg
│   └── outputs/               # Generated Grad-CAM overlays
└── demo.mp4                    # Video demonstration (manual upload)
```

## 🧠 Technical Architecture

### Pipeline Workflow

1. **Preprocessing**
   - Face detection using MTCNN
   - Face cropping and alignment
   - Resize to 224×224 pixels
   - Normalization for ResNet input

2. **Model Inference**
   - Load pretrained ResNet-18
   - Forward pass through the network
   - Generate predictions for 4 concern classes

3. **Explainability (Grad-CAM)**
   - Compute gradient-weighted class activation maps
   - Visualize which regions influenced the prediction
   - Generate colored heatmap overlays

4. **Visualization**
   - Display original image alongside concern-specific heatmaps
   - Show confidence scores for each concern
   - Save overlay images to outputs folder

## ⏱️ 24-Hour Development Context

**Important Note**: This project was developed as a one-day AI internship assignment. Due to the 24-hour timeframe:

> "This project demonstrates an end-to-end explainable AI pipeline using pretrained models and Grad-CAM heatmaps. Due to the 24-hour timeframe, concern-specific training was simulated using fixed indices to illustrate the full workflow visually. The implementation showcases the complete architecture and methodology that would be used in a production system, with the understanding that a fully trained model would require a curated dataset and extended training time."

The focus was on:
- ✅ Demonstrating the complete pipeline architecture
- ✅ Implementing Grad-CAM explainability
- ✅ Creating a clean, reproducible workflow
- ✅ Showing visual AI best practices

For a production deployment, the next steps would include:
- Collecting and labeling a specialized facial concern dataset
- Fine-tuning the model on concern-specific data
- Implementing proper train/validation/test splits
- Conducting thorough model evaluation

## 📊 Sample Results

The notebook processes three sample face images and generates:
- Original face image
- Grad-CAM overlays for each of the 4 concerns
- Confidence scores (0-100%) for each concern

Example output format:
```
Facial Concern Analysis:
━━━━━━━━━━━━━━━━━━━━━━━━━━━
Acne:               73.5%
Dark Circles:       48.1%
Redness/Rosacea:    61.2%
Wrinkles:           55.0%
```

## 🔬 Model Details

- **Architecture**: ResNet-18
- **Input Size**: 224×224×3 (RGB)
- **Pretrained Weights**: ImageNet
- **Target Layer for Grad-CAM**: layer4 (final convolutional block)
- **Concern Classes**: 4 (Acne, Dark Circles, Redness, Wrinkles)

## 🎓 Learning Outcomes

This project demonstrates proficiency in:
- Computer vision and deep learning
- Transfer learning with pretrained models
- Explainable AI techniques (Grad-CAM)
- End-to-end ML pipeline development
- Clean code practices and documentation

## 🤝 Contributing

This is an assignment project. For improvements or suggestions, please open an issue.

## 📄 License

This project is created for educational purposes as part of an AI internship assignment.

## 👤 Author

Created as part of a one-day AI internship assignment.

## 🙏 Acknowledgments

- PyTorch team for the excellent deep learning framework
- torchcam library for Grad-CAM implementation
- MTCNN for robust face detection
