import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import numpy as np
from matplotlib.ticker import MultipleLocator

# treatment start index
treatment_indexes = [213,211,209,210,213,212,\
                     207,217,216,180,202,191,\
                    212,202,186,176,192,204,\
                    222,209,195,189,251,\
                    215,198,206,218,215,190,\
                    196,201,210,186,210,202,\
                    182,211,192,192,202,200,\
                    369,398,\
                    213,207,194,209,200,197,\
                    210,214,216,202,224,193,\
                    215,230,\
                    191,209,212,207,216,189,\
                    200,193,\
                    195,215,215,154,202,212,\
                    199,217,208,202,222,206,\
                    210,209,213,214,206,207,\
                    197,213,227,195,208,180,\
                    190,207,206,219,208,212,\
                    190,197,194,205,207,199,\
                    224,223,180,221,\
                    199,203,199,222,189,203]


# Excel data, 20 frames/second

directory = 'C:/Users/11/AppData/Local/CarlaUE4/Saved'


# -------------------------------------------Code reuse---------------------------------------------------
file_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/cmy_20240104_AV_1_cut.csv'

dataframe_pre = pd.read_csv(file_path, encoding='gbk') 
dataframe_pre['IntersectionVehicleDistance(单位:cm)'] = dataframe_pre['IntersectionVehicleDistance(单位:cm)'] / 100

all_data = np.array(dataframe_pre['IntersectionVehicleDistance(单位:cm)'][100:300])  # Initialize the list with the first data to avoid a later error (array size mismatch)

for filename in os.listdir(directory):
    if filename.endswith('.csv') and '1_cut' in filename and 'AV' in filename and filename != 'cmy_20240104_AV_1_cut.csv' and filename != 'lpr_20231117_AV_1_cut.csv':

        dataframe = pd.read_csv(os.path.join(directory, filename), encoding='gbk') 

        dataframe['IntersectionVehicleDistance(单位:cm)'] = dataframe['IntersectionVehicleDistance(单位:cm)'] / 100

        all_data = np.vstack((all_data, np.array(dataframe['IntersectionVehicleDistance(单位:cm)'][100:300])))


# Compute the mean of each column
y_means = np.mean(all_data, axis=0)
x_time = np.linspace(0, 10, 200)
y_means_min = np.min(y_means) # Find the coordinates of the minimum point
x_at_min = x_time[np.argmin(y_means)]

y_treatment_time = y_means[100]

y_q1 = np.percentile(all_data, 25, axis=0)
y_q3 = np.percentile(all_data, 75, axis=0)


# ------------------Start plotting-----------------------------
fig = plt.figure(figsize=(40,20))   # In later code-reuse modules, delete this line, i.e., do not reuse it

plt.subplot(2,3,1)
# Draw the Treatment time line
plt.axvline(x=5, color='g', label='Treatment time', linestyle = '--') 
plt.text(5.3, 80,r'$Treatment\ time$',fontdict={'size':'24','color':'g'}) # The text position is the absolute position in the generated plot

# Mark the two data points
plt.plot(5, y_treatment_time, marker='o', color='red', markersize=10)  # The marker parameter ensures each point is marked
plt.text(5, y_treatment_time, f'({5}, {y_treatment_time:.2f})', ha='right', va='bottom', fontdict={'size':'20','color':'r'}) # ha is the horizontal alignment parameter and va is the vertical alignment parameter. Adjusting them changes the text position to avoid covering the actual data points
plt.plot(x_at_min, y_means_min, marker='o', color='red', markersize=10)  # The marker parameter ensures each point is marked
plt.text(x_at_min, y_means_min, f'({x_at_min:.2f}, {y_means_min:.2f})', ha='right', va='bottom', fontdict={'size':'20','color':'r'}) # ha is the horizontal alignment parameter and va is the vertical alignment parameter. Adjusting them changes the text position to avoid covering the actual data points

# Plot the mean and the 25th/75th percentile curves
plt.plot(x_time, y_means, color='blue')
plt.fill_between(x_time, y_q1, y_q3, color='lightgrey', alpha=0.5, label="25% - 75% Percentile Range")

# Configure the plot itself
plt.xlabel('Time(s)', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Distance between Ego-vehicle and AV/HV(m)', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.title('The First Experiment of AV', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.gca().xaxis.set_major_locator(MultipleLocator(1)) # Control the x-axis tick interval to 1
plt.tick_params(axis='both', labelsize=18) # Control the axis font size
# plt.show()
# plt.savefig("overall_curve_AV1.png", dpi=300, format="png", bbox_inches='tight')
# -------------------------------------------Code reuse---------------------------------------------------





# -------------------------------------------Code reuse---------------------------------------------------
file_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/cmy_20240104_AV_2_cut.csv'

dataframe_pre = pd.read_csv(file_path, encoding='gbk') 
dataframe_pre['IntersectionVehicleDistance(单位:cm)'] = dataframe_pre['IntersectionVehicleDistance(单位:cm)'] / 100

all_data = np.array(dataframe_pre['IntersectionVehicleDistance(单位:cm)'][100:300])  # Initialize the list with the first data to avoid a later error (array size mismatch)

for filename in os.listdir(directory):
    if filename.endswith('.csv') and '2_cut' in filename and 'AV' in filename and filename != 'cmy_20240104_AV_2_cut.csv' and filename != 'hyk_20240111_AV_2_cut.csv':

        dataframe = pd.read_csv(os.path.join(directory, filename), encoding='gbk') 

        dataframe['IntersectionVehicleDistance(单位:cm)'] = dataframe['IntersectionVehicleDistance(单位:cm)'] / 100

        all_data = np.vstack((all_data, np.array(dataframe['IntersectionVehicleDistance(单位:cm)'][100:300])))


# Compute the mean of each column
y_means = np.mean(all_data, axis=0)
x_time = np.linspace(0, 10, 200)
y_means_min = np.min(y_means) # Find the coordinates of the minimum point
x_at_min = x_time[np.argmin(y_means)]

y_treatment_time = y_means[100]

y_q1 = np.percentile(all_data, 25, axis=0)
y_q3 = np.percentile(all_data, 75, axis=0)


# ------------------Start plotting-----------------------------

plt.subplot(2,3,2)
# Draw the Treatment time line
plt.axvline(x=5, color='g', label='Treatment time', linestyle = '--') 
plt.text(5.3, 80,r'$Treatment\ time$',fontdict={'size':'24','color':'g'}) # The text position is the absolute position in the generated plot

# Mark the two data points
plt.plot(5, y_treatment_time, marker='o', color='red', markersize=10)  # The marker parameter ensures each point is marked
plt.text(5, y_treatment_time, f'({5}, {y_treatment_time:.2f})', ha='right', va='bottom', fontdict={'size':'20','color':'r'}) # ha is the horizontal alignment parameter and va is the vertical alignment parameter. Adjusting them changes the text position to avoid covering the actual data points
plt.plot(x_at_min, y_means_min, marker='o', color='red', markersize=10)  # The marker parameter ensures each point is marked
plt.text(x_at_min, y_means_min, f'({x_at_min:.2f}, {y_means_min:.2f})', ha='right', va='bottom', fontdict={'size':'20','color':'r'}) # ha is the horizontal alignment parameter and va is the vertical alignment parameter. Adjusting them changes the text position to avoid covering the actual data points

# Plot the mean and the 25th/75th percentile curves
plt.plot(x_time, y_means, color='blue')
plt.fill_between(x_time, y_q1, y_q3, color='lightgrey', alpha=0.5, label="25% - 75% Percentile Range")

# Configure the plot itself
plt.xlabel('Time(s)', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Distance between Ego-vehicle and AV/HV(m)', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.title('The Second Experiment of AV', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.gca().xaxis.set_major_locator(MultipleLocator(1)) # Control the x-axis tick interval to 1
plt.tick_params(axis='both', labelsize=18) # Control the axis font size
# plt.show()
# plt.savefig("overall_curve.png", dpi=300, format="png", bbox_inches='tight') 
# -------------------------------------------Code reuse---------------------------------------------------


# -------------------------------------------Code reuse---------------------------------------------------
file_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/cmy_20240104_AV_3_cut.csv'

dataframe_pre = pd.read_csv(file_path, encoding='gbk') 
dataframe_pre['IntersectionVehicleDistance(单位:cm)'] = dataframe_pre['IntersectionVehicleDistance(单位:cm)'] / 100

all_data = np.array(dataframe_pre['IntersectionVehicleDistance(单位:cm)'][100:300])  # Initialize the list with the first data to avoid a later error (array size mismatch)

for filename in os.listdir(directory):
    if filename.endswith('.csv') and '3_cut' in filename and 'AV' in filename and filename != 'cmy_20240104_AV_3_cut.csv':

        dataframe = pd.read_csv(os.path.join(directory, filename), encoding='gbk') 

        dataframe['IntersectionVehicleDistance(单位:cm)'] = dataframe['IntersectionVehicleDistance(单位:cm)'] / 100

        all_data = np.vstack((all_data, np.array(dataframe['IntersectionVehicleDistance(单位:cm)'][100:300])))


# Compute the mean of each column
y_means = np.mean(all_data, axis=0)
x_time = np.linspace(0, 10, 200)
y_means_min = np.min(y_means) # Find the coordinates of the minimum point
x_at_min = x_time[np.argmin(y_means)]

y_treatment_time = y_means[100]

y_q1 = np.percentile(all_data, 25, axis=0)
y_q3 = np.percentile(all_data, 75, axis=0)


# ------------------Start plotting-----------------------------

plt.subplot(2,3,3)
# Draw the Treatment time line
plt.axvline(x=5, color='g', label='Treatment time', linestyle = '--') 
plt.text(5.3, 80,r'$Treatment\ time$',fontdict={'size':'24','color':'g'}) # The text position is the absolute position in the generated plot

# Mark the two data points
plt.plot(5, y_treatment_time, marker='o', color='red', markersize=10)  # The marker parameter ensures each point is marked
plt.text(5, y_treatment_time, f'({5}, {y_treatment_time:.2f})', ha='right', va='bottom', fontdict={'size':'20','color':'r'}) # ha is the horizontal alignment parameter and va is the vertical alignment parameter. Adjusting them changes the text position to avoid covering the actual data points
plt.plot(x_at_min, y_means_min, marker='o', color='red', markersize=10)  # The marker parameter ensures each point is marked
plt.text(x_at_min, y_means_min, f'({x_at_min:.2f}, {y_means_min:.2f})', ha='right', va='bottom', fontdict={'size':'20','color':'r'}) # ha is the horizontal alignment parameter and va is the vertical alignment parameter. Adjusting them changes the text position to avoid covering the actual data points

# Plot the mean and the 25th/75th percentile curves
plt.plot(x_time, y_means, color='blue')
plt.fill_between(x_time, y_q1, y_q3, color='lightgrey', alpha=0.5, label="25% - 75% Percentile Range")

# Configure the plot itself
plt.xlabel('Time(s)', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Distance between Ego-vehicle and AV/HV(m)', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.title('The Third Experiment of AV', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.gca().xaxis.set_major_locator(MultipleLocator(1)) # Control the x-axis tick interval to 1
plt.tick_params(axis='both', labelsize=18) # Control the axis font size
# plt.show()
# plt.savefig("overall_curve.png", dpi=300, format="png", bbox_inches='tight') 
# -------------------------------------------Code reuse---------------------------------------------------



# -------------------------------------------Code reuse---------------------------------------------------
file_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/cmy_20240104_HV_1_cut.csv'

dataframe_pre = pd.read_csv(file_path, encoding='gbk') 
dataframe_pre['IntersectionVehicleDistance(单位:cm)'] = dataframe_pre['IntersectionVehicleDistance(单位:cm)'] / 100

all_data = np.array(dataframe_pre['IntersectionVehicleDistance(单位:cm)'][100:300])  # Initialize the list with the first data to avoid a later error (array size mismatch)

for filename in os.listdir(directory):
    if filename.endswith('.csv') and '1_cut' in filename and 'HV' in filename and filename != 'cmy_20240104_HV_1_cut.csv' and filename != 'lpr_20231117_HV_1_cut.csv' and filename != 'wln_20231222_HV_1_cut.csv':

        dataframe = pd.read_csv(os.path.join(directory, filename), encoding='gbk') 

        dataframe['IntersectionVehicleDistance(单位:cm)'] = dataframe['IntersectionVehicleDistance(单位:cm)'] / 100

        all_data = np.vstack((all_data, np.array(dataframe['IntersectionVehicleDistance(单位:cm)'][100:300])))


# Compute the mean of each column
y_means = np.mean(all_data, axis=0)
x_time = np.linspace(0, 10, 200)
y_means_min = np.min(y_means) # Find the coordinates of the minimum point
x_at_min = x_time[np.argmin(y_means)]

y_treatment_time = y_means[100]

y_q1 = np.percentile(all_data, 25, axis=0)
y_q3 = np.percentile(all_data, 75, axis=0)


# ------------------Start plotting-----------------------------

plt.subplot(2,3,4)
# Draw the Treatment time line
plt.axvline(x=5, color='g', label='Treatment time', linestyle = '--') 
plt.text(5.3, 80,r'$Treatment\ time$',fontdict={'size':'24','color':'g'}) # The text position is the absolute position in the generated plot

# Mark the two data points
plt.plot(5, y_treatment_time, marker='o', color='red', markersize=10)  # The marker parameter ensures each point is marked
plt.text(5, y_treatment_time, f'({5}, {y_treatment_time:.2f})', ha='right', va='bottom', fontdict={'size':'20','color':'r'}) # ha is the horizontal alignment parameter and va is the vertical alignment parameter. Adjusting them changes the text position to avoid covering the actual data points
plt.plot(x_at_min, y_means_min, marker='o', color='red', markersize=10)  # The marker parameter ensures each point is marked
plt.text(x_at_min, y_means_min, f'({x_at_min:.2f}, {y_means_min:.2f})', ha='right', va='bottom', fontdict={'size':'20','color':'r'}) # ha is the horizontal alignment parameter and va is the vertical alignment parameter. Adjusting them changes the text position to avoid covering the actual data points

# Plot the mean and the 25th/75th percentile curves
plt.plot(x_time, y_means, color='blue')
plt.fill_between(x_time, y_q1, y_q3, color='lightgrey', alpha=0.5, label="25% - 75% Percentile Range")

# Configure the plot itself
plt.xlabel('Time(s)', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Distance between Ego-vehicle and AV/HV(m)', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.title('The First Experiment of HV', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.gca().xaxis.set_major_locator(MultipleLocator(1)) # Control the x-axis tick interval to 1
plt.tick_params(axis='both', labelsize=18) # Control the axis font size
# plt.show()
# plt.savefig("overall_curve.png", dpi=300, format="png", bbox_inches='tight') 
# -------------------------------------------Code reuse---------------------------------------------------



# -------------------------------------------Code reuse---------------------------------------------------
file_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/cmy_20240104_HV_2_cut.csv'

dataframe_pre = pd.read_csv(file_path, encoding='gbk') 
dataframe_pre['IntersectionVehicleDistance(单位:cm)'] = dataframe_pre['IntersectionVehicleDistance(单位:cm)'] / 100

all_data = np.array(dataframe_pre['IntersectionVehicleDistance(单位:cm)'][100:300])  # Initialize the list with the first data to avoid a later error (array size mismatch)

for filename in os.listdir(directory):
    if filename.endswith('.csv') and '2_cut' in filename and 'HV' in filename and filename != 'cmy_20240104_HV_2_cut.csv' and filename != 'hyk_20240111_HV_2_cut.csv' and filename != 'lcb_20240102_HV_2_cut.csv':

        dataframe = pd.read_csv(os.path.join(directory, filename), encoding='gbk') 

        dataframe['IntersectionVehicleDistance(单位:cm)'] = dataframe['IntersectionVehicleDistance(单位:cm)'] / 100

        all_data = np.vstack((all_data, np.array(dataframe['IntersectionVehicleDistance(单位:cm)'][100:300])))


# Compute the mean of each column
y_means = np.mean(all_data, axis=0)
x_time = np.linspace(0, 10, 200)
y_means_min = np.min(y_means) # Find the coordinates of the minimum point
x_at_min = x_time[np.argmin(y_means)]

y_treatment_time = y_means[100]

y_q1 = np.percentile(all_data, 25, axis=0)
y_q3 = np.percentile(all_data, 75, axis=0)


# ------------------Start plotting-----------------------------

plt.subplot(2,3,5)
# Draw the Treatment time line
plt.axvline(x=5, color='g', label='Treatment time', linestyle = '--') 
plt.text(5.3, 80,r'$Treatment\ time$',fontdict={'size':'24','color':'g'}) # The text position is the absolute position in the generated plot

# Mark the two data points
plt.plot(5, y_treatment_time, marker='o', color='red', markersize=10)  # The marker parameter ensures each point is marked
plt.text(5, y_treatment_time, f'({5}, {y_treatment_time:.2f})', ha='right', va='bottom', fontdict={'size':'20','color':'r'}) # ha is the horizontal alignment parameter and va is the vertical alignment parameter. Adjusting them changes the text position to avoid covering the actual data points
plt.plot(x_at_min, y_means_min, marker='o', color='red', markersize=10)  # The marker parameter ensures each point is marked
plt.text(x_at_min, y_means_min, f'({x_at_min:.2f}, {y_means_min:.2f})', ha='right', va='bottom', fontdict={'size':'20','color':'r'}) # ha is the horizontal alignment parameter and va is the vertical alignment parameter. Adjusting them changes the text position to avoid covering the actual data points

# Plot the mean and the 25th/75th percentile curves
plt.plot(x_time, y_means, color='blue')
plt.fill_between(x_time, y_q1, y_q3, color='lightgrey', alpha=0.5, label="25% - 75% Percentile Range")

# Configure the plot itself
plt.xlabel('Time(s)', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Distance between Ego-vehicle and AV/HV(m)', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.title('The Second Experiment of HV', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.gca().xaxis.set_major_locator(MultipleLocator(1)) # Control the x-axis tick interval to 1
plt.tick_params(axis='both', labelsize=18) # Control the axis font size
# plt.show()
# plt.savefig("overall_curve.png", dpi=300, format="png", bbox_inches='tight') 
# -------------------------------------------Code reuse---------------------------------------------------


# -------------------------------------------Code reuse---------------------------------------------------
file_path = 'C:/Users/11/AppData/Local/CarlaUE4/Saved/cmy_20240104_HV_3_cut.csv'

dataframe_pre = pd.read_csv(file_path, encoding='gbk') 
dataframe_pre['IntersectionVehicleDistance(单位:cm)'] = dataframe_pre['IntersectionVehicleDistance(单位:cm)'] / 100

all_data = np.array(dataframe_pre['IntersectionVehicleDistance(单位:cm)'][100:300])  # Initialize the list with the first data to avoid a later error (array size mismatch)

for filename in os.listdir(directory):
    if filename.endswith('.csv') and '3_cut' in filename and 'HV' in filename and filename != 'cmy_20240104_HV_3_cut.csv' and filename != 'lcb_20240102_HV_3_cut.csv':

        dataframe = pd.read_csv(os.path.join(directory, filename), encoding='gbk') 

        dataframe['IntersectionVehicleDistance(单位:cm)'] = dataframe['IntersectionVehicleDistance(单位:cm)'] / 100

        all_data = np.vstack((all_data, np.array(dataframe['IntersectionVehicleDistance(单位:cm)'][100:300])))


# Compute the mean of each column
y_means = np.mean(all_data, axis=0)
x_time = np.linspace(0, 10, 200)
y_means_min = np.min(y_means) # Find the coordinates of the minimum point
x_at_min = x_time[np.argmin(y_means)]

y_treatment_time = y_means[100]

y_q1 = np.percentile(all_data, 25, axis=0)
y_q3 = np.percentile(all_data, 75, axis=0)


# ------------------Start plotting-----------------------------

plt.subplot(2,3,6)
# Draw the Treatment time line
plt.axvline(x=5, color='g', label='Treatment time', linestyle = '--') 
plt.text(5.3, 80,r'$Treatment\ time$',fontdict={'size':'24','color':'g'}) # The text position is the absolute position in the generated plot

# Mark the two data points
plt.plot(5, y_treatment_time, marker='o', color='red', markersize=10)  # The marker parameter ensures each point is marked
plt.text(5, y_treatment_time, f'({5}, {y_treatment_time:.2f})', ha='right', va='bottom', fontdict={'size':'20','color':'r'}) # ha is the horizontal alignment parameter and va is the vertical alignment parameter. Adjusting them changes the text position to avoid covering the actual data points
plt.plot(x_at_min, y_means_min, marker='o', color='red', markersize=10)  # The marker parameter ensures each point is marked
plt.text(x_at_min, y_means_min, f'({x_at_min:.2f}, {y_means_min:.2f})', ha='right', va='bottom', fontdict={'size':'20','color':'r'}) # ha is the horizontal alignment parameter and va is the vertical alignment parameter. Adjusting them changes the text position to avoid covering the actual data points

# Plot the mean and the 25th/75th percentile curves
plt.plot(x_time, y_means, color='blue')
plt.fill_between(x_time, y_q1, y_q3, color='lightgrey', alpha=0.5, label="25% - 75% Percentile Range")

# Configure the plot itself
plt.xlabel('Time(s)', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Distance between Ego-vehicle and AV/HV(m)', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.title('The Third Experiment of HV', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.gca().xaxis.set_major_locator(MultipleLocator(1)) # Control the x-axis tick interval to 1
plt.tick_params(axis='both', labelsize=18) # Control the axis font size
# plt.show()
plt.savefig("overall_curve.png", dpi=300, format="png", bbox_inches='tight') 
# -------------------------------------------Code reuse---------------------------------------------------