"""
The images were downloaded from:
https://www.kaggle.com/datasets/janehsieh/oral-cancer-cells-with-chemoresistance-in-vitro/data

The program is executing the following:
- load images
- throw errors if there is a problem with the image
- calculate the average pixel
- set the background to black
- compresses the file with teh lzw method
"""

# 1. Import modules


import os
import numpy as np
import tifffile as tiff

#paths of the images
REF_IMAGE = "data/reference/5nMTG_04.tif"
INPUT_DIR = "data/raw_images"
OUTPUT_DIR = "data/processed"

#class or error detection
class InvalidImageError(Exception):
    """Raised in case of an error with the image."""
    pass


def load_images():
    #append the processed files
    processed = []

    for file in sorted(os.listdir(INPUT_DIR)):
        if not file.lower().endswith((".tiff", ".tif")):
            continue

        in_path = os.path.join(INPUT_DIR, file)
        img = tiff.imread(in_path)

        valid_pixels = img[np.isfinite(img) & (img > 0.0)]
        if valid_pixels.size == 0:
            raise InvalidImageError(f"{file}: Image contains only zero pixels.")
        #"append the processed files"
        processed.append((file, img))

    return processed

def get_reference():
    #read in the images, imread()
    ref = tiff.imread(REF_IMAGE)
    valid = ref[np.isfinite(ref) & (ref > 0.0)]
    if valid.size == 0:
        raise InvalidImageError("The reference image is not valid.")
    return float(np.median(valid))

def adjust_illumination(img, target_bg):
    #first, deepcopy the image
    out = img.astype(np.float32).copy()
    #the masking: check the image's pixels, and whether they are above a certian level
    mask = np.isfinite(out) & (out > 100)
    # the median of the selected pixels
    current_bg = np.median(out[mask])

    scale = target_bg / current_bg
    out[mask] = out[mask] * scale

    # Clip to 0-255 and convert back to uint8 so standard viewers display it properly
    out = np.clip(out, 0, 255).astype(np.uint8)
    return out


if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    images = load_images()
    ref = get_reference()
    print(f"Reference median brightness: {ref:.2f}")

    for file, image in images:
        #by setting the target_bg to 0, the backgorund will be black
        calibrated = adjust_illumination(image, 0)
        out_path = os.path.join(OUTPUT_DIR, file)
        #lzw compression: Lempel–Ziv–Welch lossless data compression
        tiff.imwrite(out_path, calibrated, compression="lzw", predictor=2)

        print(f"Saved {file} | shape: {calibrated.shape} | new median: {np.median(calibrated):.2f}")


    #check images before and after
    # save these values to prove the changes during the process
    #this is only for diagnostics purposes
    """
    raw = tiff.imread("data/raw_images/5nMTG_08.tif")
    proc = tiff.imread("data/processed/5nMTG_08.tif")
    print("Identical:", np.array_equal(raw, proc), "| Max pixel diff:",
          np.max(np.abs(raw.astype(int) - proc.astype(int))))
    """


