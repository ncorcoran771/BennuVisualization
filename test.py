from astropy.io import fits
from astropy.utils.data import get_pkg_data_filename
from astropy.visualization import simple_norm
import matplotlib.pyplot as plt
import numpy as np

path = get_pkg_data_filename("data/Images/Img1.fits")
fits.open(path)

with fits.open(path) as hdul:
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
