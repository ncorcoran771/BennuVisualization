from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename
from astropy.visualization import simple_norm
import matplotlib.pyplot as plt
import numpy as np
import argparse
import xml.etree.ElementTree as ET

#main function to parse command line arguments and display FITS image with different stretches
def __main__():
    parser = argparse.ArgumentParser(description="Display FITS image with different stretches.")
    parser.add_argument("Image", type=str, help="Path to the FITS file to display.")
    args = parser.parse_args()

    if args.Image is not None:
        print(f"Opening File: {args.Image}.fits & {args.Image}.xml")
        OpenFitsFile(args.Image + ".fits")
        OpenXMLFile(args.Image + ".xml")


def OpenFitsFile(path):
    fitsPath = get_pkg_data_filename(path)
    fits.open(fitsPath)

    with fits.open(fitsPath) as hdul:
        hdul.info()
        header = hdul[0].header
        data = hdul[0].data

    print(data.shape, data.dtype)
    print("min/median/max:", np.min(data), np.median(data), np.max(data))

    stretches = {"linear", "log", "sqrt", "asinh"}
    for stretch in stretches:
        norm = simple_norm(data, stretch=stretch, percent=99.5)
        plt.imshow(data, cmap='gray', origin='lower', norm=norm)
        plt.colorbar()
        plt.title(f"FITS Image - {stretch.capitalize()} Stretch")
        plt.show()

def OpenXMLFile(path):
    xmlPath = get_pkg_data_filename(path)
    tree = ET.parse(xmlPath)
    root = tree.getroot()
    target = "time"
    exists = any(
        (elem.text and target.lower() in elem.text.lower()) or
        any(target.lower() in val.lower() for val in elem.attrib.values())
        for elem in root.iter())
    print("Found:", exists)  # True

if __name__ == "__main__":
    __main__()