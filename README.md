# Architectural Floor Plan Detection

A computer vision and data annotation project using RoboFlow to automatically detect and classify architectural features in 2D CAD floor plans.

---

## Project Goals

This project aims to automate the detection and classification of key structural and spatial elements found in 2D architectural floor plan drawings:

- **Doors** – Identify door openings and swing arcs
- **Windows** – Locate window placements along walls
- **Staircases** – Detect staircase regions and their orientation
- **Load-Bearing Walls** – Distinguish load-bearing walls from partition walls

By training an object detection model on annotated floor plan images, the goal is to reduce manual interpretation time for architects, engineers, and construction professionals.

---

## Data Collection Strategy

### Sources
- Publicly available architectural datasets (e.g., CVC-FP, R2V, RPLAN)
- CAD exports (DXF/DWG converted to PNG/JPEG raster images)
- Scanned physical blueprints digitized at ≥ 300 DPI
- Synthetic floor plans generated via procedural tools

### Preprocessing
1. Convert all CAD drawings to rasterized images (PNG, 1024×1024 or higher)
2. Normalize contrast and brightness to improve annotation consistency
3. Remove metadata overlays (title blocks, north arrows) that may confuse the model
4. Split dataset into **train / validation / test** sets (70% / 15% / 15%)

### Data Augmentation
- Random rotation (0°, 90°, 180°, 270°) to handle varying plan orientations
- Horizontal and vertical flipping
- Brightness and contrast jitter to simulate scan quality variation
- Mosaic augmentation for small-object robustness

---

## RoboFlow Annotation Workflow

### 1. Project Setup
1. Create a new project in [RoboFlow](https://roboflow.com) of type **Object Detection**.
2. Define the following classes:
   - `door`
   - `window`
   - `staircase`
   - `load_bearing_wall`

### 2. Image Upload
- Upload preprocessed floor plan images via the RoboFlow web UI or the Python SDK.
- Organize images into batches by building type or source dataset.

### 3. Annotation
- Use RoboFlow's built-in labeling tool to draw bounding boxes around each feature.
- Apply **smart polygon** or **bounding box** annotation depending on feature geometry:
  - Bounding boxes recommended for doors, windows, and staircases
  - Polygon annotations recommended for load-bearing wall segments
- Enable **Label Assist** (RoboFlow's AI-assisted labeling) to accelerate annotation.

### 4. Quality Control
- Use RoboFlow's **annotation review** workflow to flag uncertain labels.
- Set a minimum IoU threshold of 0.5 for inter-annotator agreement checks.
- Discard or re-annotate images with fewer than 2 visible labeled features.

### 5. Dataset Versioning & Export
- After annotation, generate a dataset version in RoboFlow with augmentations applied.
- Export in **YOLOv8** format (or COCO JSON if using a different framework).
- Note the **dataset version URL** and **API key** for use in `download_dataset.py`.

---

## Repository Structure

```
MY-PROJECT/
├── README.md               # Project documentation (this file)
├── requirements.txt        # Python dependencies
├── download_dataset.py     # Script to fetch the dataset via RoboFlow API
└── .gitignore
```

---

## Getting Started

### Prerequisites
- Python 3.8+
- A [RoboFlow](https://roboflow.com) account with an annotated dataset version

### Installation

```bash
pip install -r requirements.txt
```

### Download the Dataset

Set your RoboFlow API key and dataset details in `download_dataset.py`, then run:

```bash
python download_dataset.py
```

This will download the annotated dataset to a local `dataset/` directory ready for model training.

---

## License

See [LICENSE](LICENSE) for details.
