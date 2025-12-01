import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np # <-- ADDED: Necessary for np.arange

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    x = df['Year']
    y = df['CSIRO Adjusted Sea Level']
    # fig, ax = plt.subplots(figsize=(12,12)) # Removed unnecessary figsize args and fig, ax unpack for scatter
    plt.scatter(x, y) # Use plt.scatter() directly

    # Create first line of best fit (using all data)
    reg = linregress(x, y)
    
    # FIX 1: Correct the starting year for the first prediction line.
    # Start from the earliest year in the data (df['Year'].min()) and extend to 2050.
    x_forecast = np.arange(df['Year'].min(), 2051) 
    y_forecast = reg.slope * x_forecast + reg.intercept
    plt.plot(x_forecast, y_forecast, 'r', label='Fit 1880-2050')

    # Create second line of best fit (using data from year 2000 onwards)
    df_forc = df.loc[df['Year'] >= 2000]
    x_forc = df_forc['Year']
    y_forc = df_forc['CSIRO Adjusted Sea Level']

    new_reg = linregress(x_forc, y_forc)
    
    # Second line prediction: starts at 2000 and extends to 2050.
    new_x_forecast = np.arange(2000, 2051)
    new_y_forecast = new_reg.slope * new_x_forecast + new_reg.intercept
    plt.plot(new_x_forecast, new_y_forecast, 'orange', label='Fit 2000-2050')

    # Add labels and title
    plt.title('Rise in Sea Level')
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    
    # FIX 2: Adjust the x-axis tick generation.
    # The test expects ticks to start at 1850 and go in steps of 25.
    plt.xticks(np.arange(1850, 2076, 25)) 
    
    plt.legend() # Added legend for clarity on the plot lines

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()