import numpy as np
import matplotlib.pyplot as plt


# The given numpy.ndarray data
# TimeHeadWay data
data_1 = np.array([0.24101946, 0.17675284, 0.10952189, 0.05767684, 0.06287935, 0.08074026])


# speed of ego-vehicle
data_2 = np.array([0.22108925, 0.17686863, 0.13718772, 0.0710816, 0.07588244,  0.05809805])


# focus distance
data_3 = [1.64741848e-01, 2.23047297e-01, 1.07095170e-01, 7.93058262e-02, 4.24944570e-02, 1.08321399e-01]


plt.figure(figsize=(22,4))

plt.subplot(1,3,2)
# Create the y coordinates of the bar chart
y_pos = np.arange(len(data_1))

# Create a horizontal bar chart
plt.barh(y_pos, data_1)

# Set the y-axis labels
plt.yticks(y_pos, ['X0', 'X1', 'X2', 'X6', 'X7', 'X9'])

# Add x-axis and y-axis labels
plt.xlabel('Importance', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Features', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.tick_params(labelsize=16)

# Set the chart title
plt.title('(b) Y1', fontdict={'family' : 'Times New Roman', 'size'   : 28})



plt.subplot(1,3,1)
# Create the y coordinates of the bar chart
y_pos = np.arange(len(data_2))

# Create a horizontal bar chart
plt.barh(y_pos, data_2)

# Set the y-axis labels
plt.yticks(y_pos, ['X0', 'X1', 'X2', 'X4', 'X6', 'X9'])

# Add x-axis and y-axis labels
plt.xlabel('Importance', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Features', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.tick_params(labelsize=16)

# Set the chart title
plt.title('(a) Y0', fontdict={'family' : 'Times New Roman', 'size'   : 28})


plt.subplot(1,3,3)
# Create the y coordinates of the bar chart
y_pos = np.arange(len(data_3))

# Create a horizontal bar chart
plt.barh(y_pos, data_3)

# Set the y-axis labels
plt.yticks(y_pos, ['X0', 'X1', 'X2', 'X4', 'X8', 'X9'])

# Add x-axis and y-axis labels
plt.xlabel('Importance', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.ylabel('Features', fontdict={'family' : 'Times New Roman', 'size'   : 24})
plt.tick_params(labelsize=16)

# Set the chart title
plt.title('(c) Y2', fontdict={'family' : 'Times New Roman', 'size'   : 28})



# Show the chart
# plt.show()
plt.savefig("Top6feature_importance_histogram.png", dpi=300, format="png", bbox_inches='tight')
