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

basedir = "/mnt/data4/Incucyte/test_imgs/seg"
files = ["Phase_C3_5_03d17h53m_cp_masks_000.tif",
         "Phase_C3_5_03d23h53m_cp_masks_000.tif",
         "Phase_C3_5_04d05h53m_cp_masks_000.tif",
         "Phase_C3_5_04d12h00m_cp_masks_000.tif",
         "Phase_C3_5_04d17h53m_cp_masks_000.tif",
         "Phase_C3_5_04d23h53m_cp_masks_000.tif",
         "Phase_C3_5_05d05h53m_cp_masks_000.tif"]

ecc_th = 0.85

times = []
ncells = []
ncells_unfilt = []
for fname in files:
    im = imread("/".join([basedir, fname]))
    time = fname.split("_")[3]
    times.append(int(time[0:2]) * 24 + int(time[3:5]))

    ncells_unfilt.append(im.max())

    #the images are already labelled, we can directly compute region properties
    prps = regionprops(im)

    plt.figure()
    plt.imshow(label2rgb(im))

    plt.figure()
    plt.boxplot([pr.eccentricity for pr in prps])
    plt.ylim([0, 1])
    plt.ylabel("Eccentricity")

    prps = [pr for pr in prps if pr.eccentricity < ecc_th]

    im2 = np.zeros(im.shape)
    for pr in prps:
        im2[pr.coords[:,0], pr.coords[:,1]] = pr.label

    plt.figure()
    plt.imshow(label2rgb(im2))

    ncells.append(len(prps))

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
