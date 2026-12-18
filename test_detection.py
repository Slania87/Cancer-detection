"""
Pytest suite for validating microscopy image preprocessing.
It tests:

- load images, measures load time, performance
- consistency of the background
"""


# 1. Import modules

import os
import time
import numpy as np
import pytest
import tifffile as tiff

OUTPUT_DIR = "data/processed"

# 2. Load processed images

@pytest.fixture(scope="module")
def processed_images():
    """Loads all processed TIFF images once and measures load latency."""
    assert os.path.exists(OUTPUT_DIR), f"Directory '{OUTPUT_DIR}' does not exist."
    files = sorted(f for f in os.listdir(OUTPUT_DIR) if f.lower().endswith((".tif", ".tiff")))
    assert len(files) > 0, f"No TIFF files found in '{OUTPUT_DIR}'."

    t0 = time.perf_counter()
    loaded = [(f, tiff.imread(os.path.join(OUTPUT_DIR, f))) for f in files]
    load_ms = (time.perf_counter() - t0) * 1000

    print(f"\n[Benchmark - Load] {len(loaded)} images loaded in {load_ms:.2f} ms ({load_ms/len(loaded):.2f} ms/img)")
    return loaded

# 3. Step 1: Test loading the images
def test_load_images(processed_images):
    """Verify all loaded images are valid, non-empty uint8 arrays."""
    t0 = time.perf_counter()
    #test whether the image is correct
    for file, img in processed_images:
        assert img.size > 0, f"{file}: Image is empty"
        assert img.dtype == np.uint8, f"{file}: Expected uint8, got {img.dtype}"
    #calculate the performance time
    verify_ms = (time.perf_counter() - t0) * 1000

    print(f"\n[Loading time {len(processed_images)} images in {verify_ms:.2f} ms")

# 3. Step 2: Test the consistency of the background
def test_background(processed_images):
    for file, img in processed_images:
        #calculates the value beneath the test will fail, upper quartile
        bg = np.percentile(img, 25)
        print(f"\n Brightness {file}: bg={bg:.1f}")
        #set tolerance
        assert bg <= 5.0, f"{file}: Background too bright ({bg:.1f} > 5.0)"

