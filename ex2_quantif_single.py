#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Apr 15 15:49:24 2026

@author: pierre
"""
import numpy
import skimage
from matplotlib import pyplot as plt

#replace by the path to a segmented image
im = skimage.io.imread("/mnt/data4/EMBL_EBI/amyloid_images_seg/C2-Batch2_Mouse1_Scramble_Well9_FAD_Positive_Scrambled_100123.lif - Region 4_15_Simple Segmentation.tif")

#set the background to 0 instead of class label of 1
im[im == 1] = 0


plt.figure(figsize=(10,10))
plt.imshow(im)

#relpace by a call to skimage.measure.label on im
labs = skimage.measure.label(im)

#replace None by the computation of the number of components
print("Num components =", numpy.max(labs))


#UNCOMMENT these lines once you have computed the label images
plt.figure(figsize=(10,10))
plt.imshow(skimage.color.label2rgb(labs, bg_label=0))

#replace None by a call to skimage.measure.regionprops
props = skimage.measure.regionprops(labs)

#fill the following list with the areas and eccentricities of each label region
areas = []
eccs = []
for pr in props:
    areas.append(pr.area)
    eccs.append(pr.eccentricity)

#UNCOMMENT these lines once you have filled areas and eccs
plt.figure(figsize=(5,5))
plt.hist(numpy.log(areas), bins=50)
plt.xlabel("Aggregates area (pixel^2)")
plt.ylabel("Count")

plt.figure(figsize=(5,5))
plt.hist(eccs, bins=50)
plt.xlabel("Aggregates eccentricity")
plt.ylabel("Count")