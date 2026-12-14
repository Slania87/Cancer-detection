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

- # https://zenodo.org/records/15277489
  # https://www.ebi.ac.uk/biostudies/BioImages/studies/S-BIAD2001


Benchmarks:


Data structure:

cancer-detection-preprocessing/
├── src/
│   ├── detection.py              # Main preprocessing, QC, calibration, and correction pipeline
│   └── generate_synthetic_wsi.py # Utility to tile small microscopy images into multi-GB BigTIFFs
├── tests/
│   └── test_detection.py         # Pytest suite verifying determinism, zero data loss, and QC rejections
├── data/                         # Sample or reference TIFFs (gitignored for large files)
├── results/
│   └── benchmark_report.json     # Auto-generated latency, memory, and entropy benchmarks
├── requirements.txt
└── README.md



