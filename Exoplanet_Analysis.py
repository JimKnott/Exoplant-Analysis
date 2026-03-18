#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Jul 26 10:22:29 2023

@author: james_knott
"""
#%%
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np


#%%
#Importing the data file 
data = pd.read_csv(r'/Users/james_knott/Exoplanet Analyist /exoplanet_data.csv', skiprows=96)
pd.read_csv("exoplanet_data.csv", skiprows=96)
#%%
#A basic barchart of the different detection methods used 
#-----------------------------------------------------------
#Find total number of times each method was used
tot_method = data['discoverymethod'].value_counts().reset_index()
tot_method.columns = ['Method','Total']
#Selecting the three most widly used techniques
tot_method = tot_method.loc[(tot_method['Method'] == 'Transit')\
                            |(tot_method['Method'] == 'Radial Velocity')\
                            |(tot_method['Method'] == 'Microlensing')]
#plotting a bar chart 
plt.bar(tot_method['Method'],tot_method['Total'])
plt.xlabel('Method')
plt.ylabel('Total')
plt.show()
#%%
#Plotting the Orbital period agaisnt mass of each planet with a color code for each technique 
#--------------------------------------------------------------------------------
#selecting the right data
orb_mass_data = data[['discoverymethod','pl_orbper','pl_bmassj','']].dropna()
orb_mass_data = orb_mass_data.loc[(orb_mass_data['discoverymethod'] == 'Transit')\
                                  | (orb_mass_data['discoverymethod'] == 'Radial Velocity')]
#plotting the scatterplot 
fig, ax = plt.subplots()
colors = {'Transit':'blue','Radial Velocity':'orange'}
ax.scatter(orb_mass_data['pl_orbper'] , orb_mass_data['pl_bmassj']  , edgecolors = orb_mass_data['discoverymethod'].map(colors), facecolors = 'None' , alpha = 0.5)
#Creating a colour coded legend
blue_patch = mpatches.Patch(facecolor = 'None', edgecolor = 'blue' , label = 'Transit')
orange_patch = mpatches.Patch(facecolor = 'None', edgecolor = 'orange' , label = 'Radial Velocity')
plt.legend(handles = [blue_patch , orange_patch])
#Setting the scale of each axis
plt.yscale('log')
plt.xscale('log')
plt
#labelling each axis 
plt.xlabel('Orbit Period (days)')
plt.ylabel('Mass (Jupiter Mass)')

plt.show()

#%%
#Now create a Histogram to show the Mass and Orbit period distribution for each method 
#Transit orbit

transit_data = orb_mass_data.loc[(orb_mass_data['discoverymethod'] == 'Transit')]
transit_orb = transit_data['pl_orbper']
transit_orb = transit_orb.loc[transit_orb < 200]
plt.hist(transit_orb, bins = 30, color = 'blue')
plt.title('Transit')
plt.ylabel('Count')
plt.xlabel('Orbit Period')

#%%

#Trasnit Mass
transit_mass = transit_data['pl_bmassj']
transit_mass = transit_mass.loc[transit_mass < 0.1]
plt.hist(transit_mass, bins = 30, color = 'blue')
plt.title('Transit mass distribution')
plt.ylabel('Count')
plt.xlabel('Jupiter Masses')
#%%
#Radial Velocity 
radial_velocity__data = orb_mass_data.loc[(orb_mass_data['discoverymethod'] == 'Radial Velocity')]
radial_velocity_orb = radial_velocity__data['pl_orbper']
radial_velocity_orb = radial_velocity_orb.loc[radial_velocity_orb < 200]
plt.hist(radial_velocity_orb, bins = 30, color = 'orange')
plt.title('Radial Velocity')
plt.ylabel('Count')
plt.xlabel('Orbit Period')
#%%
#Radial Mass 
radial_velocity_mass = radial_velocity__data['pl_bmassj']
radial_velocity_mass = radial_velocity_mass.loc[radial_velocity_mass < 10]
plt.hist(radial_velocity_mass, bins = 30, color = 'orange')
plt.title('Radial Velocity mass')
plt.ylabel('Count')
plt.xlabel('Jupiter Masses')
#%%
#Finding the surface area ratio to planet against the sun it is orbiting 
earth_radius = 6.371e6
sun_radius = 6.96e8 
radius_data = data[['discoverymethod','pl_rade','st_rad']].dropna()

#Convert the radius of planets to surface area in m^2 
radius_data['pl_radius'] = radius_data['pl_rade'].apply(lambda x : 4*np.pi*(x*earth_radius)**2)

#Convert the radius of sun to surface area in m^2
radius_data['st_radius'] = radius_data['st_rad'].apply(lambda x : 4*np.pi*(x*sun_radius)**2)

#Only investigating Transits 
radius_data = radius_data.loc[(radius_data['discoverymethod'] == 'Transit')]

#Colunm for ratio
radius_data['ratio'] = radius_data['pl_radius']/radius_data['st_radius']
radius_data['ratio'] = radius_data['ratio'].loc[radius_data['ratio'] > 0.0001]
#Histogram of ratio
plt.scatter(radius_data['ratio'], radius_data['st_rad'])
plt.xscale('log')
plt.yscale('log')
#%%
#H-R diagram
HR_data = data[['sy_gaiamag' , 'st_teff', 'sy_dist','discoverymethod']].dropna()
HR_data = HR_data.loc[(HR_data['discoverymethod'] == 'Transit')\
                                  | (HR_data['discoverymethod'] == 'Radial Velocity')]

m = HR_data['sy_gaiamag']
d = HR_data['sy_dist']
#Calculate the Absolute Magnitude of Stars 
abs_mag = []
for m,d in zip(m,d):
    result = [(m-(2.5*np.log10((d/10)**2)))]
    abs_mag.append(result)
#Creating colour coded plot
fig, ax = plt.subplots()
colors = {'Transit':'blue','Radial Velocity':'orange'}
#Plotting a scatter plot
ax.scatter(HR_data['st_teff'] , abs_mag  , edgecolors = HR_data['discoverymethod'].map(colors), facecolors = 'None' , alpha = 0.5)

#Creating a colour coded legend
blue_patch = mpatches.Patch(facecolor = 'None', edgecolor = 'blue' , label = 'Transit')
orange_patch = mpatches.Patch(facecolor = 'None', edgecolor = 'orange' , label = 'Radial Velocity')
plt.legend(handles = [blue_patch , orange_patch])
#
plt.xscale('log')
plt.gca().invert_yaxis()
plt.gca().invert_xaxis()
plt.xlabel('Effective Temperature(K)')
plt.ylabel('Absolute Magnitude')
plt.show()

