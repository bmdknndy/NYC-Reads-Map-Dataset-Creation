#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created 08/2025

@author: bmdknndy
"""
##### Set up
import os
#from nycschools import schools
#from tabulate import tabulate
#import pandas as pd
from img2table.document import Image
from img2table.ocr import TesseractOCR

print("Current Working Directory:", os.getcwd())
new_directory_path = "/Users/bradykennedy/Desktop/Coding/Projects/StarLearningCenterMaps"
try:
    os.chdir(new_directory_path)
    print("New Working Directory:", os.getcwd())
except FileNotFoundError:
    print(f"Error: The directory '{new_directory_path}' does not exist.")
except NotADirectoryError:
    print(f"Error: The path '{new_directory_path}' is not a directory.")
except PermissionError:
    print(f"Error: You do not have permission to access '{new_directory_path}'.")

##### Load, clean, and save school-level data 
#schools_df = schools.load_school_demographics()

#schools_df.columns

#cols = ["district","boro","school_name"]

#schools_df = pd.DataFrame(schools_df[cols])

#schools_df["school_name"] = schools_df["school_name"].str.strip()

#schools_df["sboro"] = schools_df["boro"].str.strip()

#schools_df["district"] = schools_df["district"].astype(int)

#schools_df = schools_df.drop_duplicates()

#print((tabulate(schools_df.tail(10))))

#print("Current Working Directory:", os.getcwd())

#schools_df.to_csv("./ProcessedData/SchoolLevelClean.csv")
#####

##### Extract, clean, and save NYC Reads Curriculum Data

ocr = TesseractOCR(lang="eng") 

image = Image("./RawData/NYCReadsCurriculaTable.png")

