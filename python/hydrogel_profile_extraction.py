# -*- coding: utf-8 -*-
"""
Created on Sun Apr 21 19:06:10 2024

@author: SPL_ImageAnalysis-WS
"""

import numpy as np
import imageio
from skimage import filters, morphology
import matplotlib.pyplot as plt
import os
from joblib import Parallel, delayed
import time

# Record the start time
start_time = time.time()

# Insert the folder path where your z stacks are located
folder_path = r'G:\My Drive\20240605_Greiner384_Hydra\z_stacks\DonutShape\tiff'

# Define um/px aspect ratio related to the objective used and the z-stack step size
xy_um_pix = 0.67
step_um = 2

def process_file(file_path, step_um, xy_um_pix):
    """
    Process a single file to create a height map from a z-stack.

    Parameters:
    file_path (str): Path to the .tif file to be processed
    step_um (float): Step size in micrometers
    xy_um_pix (float): Aspect ratio in micrometers per pixel

    Returns:
    np.ndarray: Height map of the processed z-stack
    """
    # Read the image stack from the file
    images = imageio.mimread(file_path, memtest=False)  # Prevent large files from causing memory issues
    images = np.array(images)  # Ensure images is a numpy array

    # Apply Otsu's thresholding method
    threshold_value = filters.threshold_otsu(images)
    binary_stack = images > threshold_value

    # Apply morphological closing to smooth the binary stack
    selem = morphology.ball(2)  # Use ball for 3D closing
    smoothed_stack = morphology.closing(binary_stack, selem)

    # Calculate height map
    height_map = np.zeros(smoothed_stack.shape[1:3])
    for i in range(smoothed_stack.shape[1]):
        for j in range(smoothed_stack.shape[2]):
            column = smoothed_stack[:, i, j]
            if np.any(column):
                first_signal = np.argmax(column)
                last_signal = len(column) - 1 - np.argmax(column[::-1])
                height_map[i, j] = (last_signal - first_signal + 1) * step_um
    return height_map

def plot_height_profiles(folder_path, xy_um_pix, step_um, title, window_size=15):
    """
    Plot height profiles of z-stacks in a specified folder.

    Parameters:
    folder_path (str): Path to the folder containing .tif files
    xy_um_pix (float): Aspect ratio in micrometers per pixel
    step_um (float): Step size in micrometers
    title (str): Title of the plot
    window_size (int): Window size for moving average smoothing (default is 15)
    """
    plt.figure(figsize=(18, 6))
    # Get a list of .tif files in the folder
    files = [os.path.join(folder_path, f) for f in os.listdir(folder_path) if f.endswith('.tif')]
    
    # Process files in parallel
    results = Parallel(n_jobs=-1)(delayed(process_file)(file, step_um, xy_um_pix) for file in files)

    # Collect profiles and calculate the average profile
    profiles = []
    for file, height_map in zip(files, results):
        if height_map is not None:
            line_index = height_map.shape[0] // 2  # Use the middle row for the profile
            line_profile = height_map[line_index, :]
            
            # Apply moving average smoothing
            smoothed_profile = moving_average(line_profile, window_size)
            
            profiles.append(smoothed_profile)
    
    # Calculate the average profile
    average_profile = np.mean(profiles, axis=0)
    
    # Plot individual profiles
    for file, smoothed_profile in zip(files, profiles):
        x_coordinates = np.arange(len(smoothed_profile)) * xy_um_pix
        plt.plot(x_coordinates, smoothed_profile, label=f'{os.path.basename(file)[:-4]}')
        
        # Find start and end points of data
        start_index = np.argmax(smoothed_profile > 0)
        end_index = len(smoothed_profile) - np.argmax(smoothed_profile[::-1] > 0) - 1

        print(f"Start index: {start_index}, End index: {end_index}, Length of the gel {os.path.basename(file)[:-4]}: {end_index - start_index} um")

    # Plot the average profile in black with a thicker line
    x_coordinates = np.arange(len(average_profile)) * xy_um_pix
    plt.plot(x_coordinates, average_profile, color='black', linewidth=3, label='Average Profile')
    
    plt.xlabel('Position (um)')
    plt.ylabel('Height (um)')
    #plt.xticks(np.arange(0, 5000, 100))
    plt.yticks(np.arange(0, 50, 5))
    
    plt.title(title, weight='bold')
    
    plt.legend(loc='upper left', bbox_to_anchor=(1, 1))
    plt.subplots_adjust(right=0.75)
    plt.show()

# Define a function for moving average smoothing
def moving_average(x, window_size):
    """
    Calculate the moving average of a 1D array.

    Parameters:
    x (np.ndarray): Input array
    window_size (int): Window size for the moving average

    Returns:
    np.ndarray: Smoothed array
    """
    return np.convolve(x, np.ones(window_size) / window_size, mode='same')

# Plot height profiles
plot_height_profiles(folder_path, xy_um_pix, step_um, "10% FG / 0.5% TG - 1 uL", window_size=15)

# Record the end time
end_time = time.time()
elapsed_time = end_time - start_time
print(f"Script executed in: {elapsed_time:.2f} seconds")

