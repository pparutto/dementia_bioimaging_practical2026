#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Apr 13 10:34:26 2026

@author: pierre
"""

from skimage.io import imread
from skimage.measure import regionprops
from matplotlib import pyplot as plt
import numpy as np
from skimage.color import label2rgb

#enter the folder containing the segmented images
basedir = ""
#enter the different filenames to process here in chronological order
files = []

XX = "replace me by something"

#find an appropriate threshold
ecc_th = XX

times = []
ncells = []
ncells_unfilt = []
for fname in files:
    im = imread("/".join([basedir, fname]))
    time = fname.split("_")[3]
    times.append(int(time[0:2]) * 24 + int(time[3:5]))

    #compute maximum of im
    ncells_unfilt.append()

    #the images are already labelled, we can directly compute region properties
    prps = regionprops(im)

    plt.figure()
    plt.imshow(label2rgb(im))

    plt.figure()
    plt.boxplot([pr.eccentricity for pr in prps])
    plt.ylim([0, 1])
    plt.ylabel("Eccentricity")

    #remove regions with eccentricities < ecc_th
    prps = XX

    im2 = np.zeros(im.shape)
    for pr in prps:
        im2[pr.coords[:,0], pr.coords[:,1]] = pr.label

    plt.figure()
    plt.imshow(label2rgb(im2))

    #compute the number of filtered cells
    ncells.append()

plt.figure()
plt.plot([t - times[0] for t in times], ncells_unfilt, 'r')
plt.plot([t - times[0] for t in times], ncells, 'k')
plt.ylabel("Number of detected cells")
plt.xlabel("Time (hr)")
plt.legend(["Unfiltered", "filtered"])

plt.figure()
plt.plot([t - times[0] for t in times], [n / ncells_unfilt[0] for n in ncells_unfilt], 'r')
plt.plot([t - times[0] for t in times], [n / ncells[0] for n in ncells], 'k')
plt.ylabel("Number of detected cells (normalised to t0)")
plt.xlabel("Time (hr)")
plt.legend(["Unfiltered", "filtered"])
