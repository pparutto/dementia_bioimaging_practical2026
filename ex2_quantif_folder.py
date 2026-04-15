#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Apr 15 16:03:42 2026

@author: pierre
"""
import os
import numpy
import skimage
from matplotlib import pyplot as plt

indir = "/mnt/data4/EMBL_EBI/amyloid_images_seg/"

num_components = []
areas = []
eccs = []
for fname in os.listdir(indir):
    im = skimage.io.imread("/".join([indir, fname]))

    im[im == 1] = 0

    labs = skimage.measure.label(im)
    num_components.append(numpy.max(labs))
    props = skimage.measure.regionprops(labs)

    for pr in props:
        areas.append(pr.area)
        eccs.append(pr.eccentricity)

plt.figure(figsize=(5,5))
plt.hist(num_components, bins=50)
plt.xlabel("Number of aggregates per fov")
plt.ylabel("Count")


plt.figure(figsize=(5,5))
plt.hist(numpy.log(areas), bins=50)
plt.xlabel("Aggregates area (log(pixel^2))")
plt.ylabel("Count")

plt.figure(figsize=(5,5))
plt.hist(eccs, bins=50)
plt.xlabel("Aggregates eccentricity")
plt.ylabel("Count")
