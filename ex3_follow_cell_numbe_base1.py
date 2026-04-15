#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Apr 13 10:34:26 2026

@author: pierre
"""

from skimage.io import imread
from matplotlib import pyplot as plt

#enter the folder containing the segmented images
basedir = ""
#enter the different filenames to process here in chronological order
files = []


times = []
ncells_unfilt = []
for fname in files:
    im = imread("/".join([basedir, fname]))
    time = fname.split("_")[3]
    times.append(int(time[0:2]) * 24 + int(time[3:5]))

    #compute maximum of im
    ncells_unfilt.append()

#Display raw number of cells as a function of time
plt.figure()
plt.plot([t - times[0] for t in times], ncells_unfilt, 'r')
plt.ylabel("Number of detected cells")
plt.xlabel("Time (hr)")

#Display normalised number of cells as a function of time
plt.figure()
plt.plot([t - times[0] for t in times], [n / ncells_unfilt[0] for n in ncells_unfilt], 'r')
plt.ylabel("Number of detected cells (normalised to t0)")
plt.xlabel("Time (hr)")
