# Cancer detection
Cancer cell detection from microscopic images, analyzing the cell's environment


General usage

The program aims to accomplish the following:
- Load the images
- Check the image
- Adjust the illumination
- Adjust the brightness
- Check benchmarks


The images are from:

 https://zenodo.org/records/15277489
 
 https://www.ebi.ac.uk/biostudies/BioImages/studies/S-BIAD2001


Benchmarks:


Data structure:

cancer-detection-preprocessing/

│
├── detection.py

│   # Main preprocessing, background removal,

│   # masking, quality control, and image correction pipeline

│
├── test_detection.py

│   # Pytest suite verifying image loading, background removal,

│   # masking, image integrity, and quality control

│
├── data/

│   ├── raw_images/

│   │   # Original TIFF microscopy images

│   │
│   ├── processed/

│   │   # Preprocessed and masked images

│   │
│   └── reference/

│       # Reference TIFF images for validation and comparison

│


Features
Preprocessing Pipeline (detection.py)
Image Loading & Validation: It takes .tif / .tiff files from data/raw_images  input and raises a custom InvalidImageError if an image contains only zero or non-finite pixels.

Reference Calculation: Computes the median brightness of valid pixels of the reference image (data/reference/5nMTG_04.tif).

Background Illumination Adjustment: Checks the pixels above a threshold (> 100) toward the target background level (target_bg = 0), clips values to [0, 255], and converts the result to uint8.

Lossless LZW Compression: Saves processed images to data/processed using Lempel–Ziv–Welch (lzw) compression.

Automated Verification (test_detection.py)
Processing the images (processed_images): Loads all processed TIFF files once and prints total and per-image disk load latency (ms).

Load Validation (test_load_images): Verifies that every output image is non-empty, formatted as uint8, and prints verification time (ms).

Background Consistency (test_background): Checks the 25th percentile pixel brightness of each processed image and asserts that it stays near black (<= 5.0).
