import numpy as np
import matplotlib.pyplot as plt

# The given numpy.ndarray data
# TimeHeadWay data
""" data = np.array([0.24101946, 0.17675284, 0.10952189, 0,         0,         0.04512747,
 0.04636974, 0,         0.0151872,  0.0217685,  0.00092308, 0.00790309,
 0,         0.01491475, 0.05767684, 0.06287935, 0.03585645, 0,
 0.02744681, 0.02929361, 0.02661867, 0.08074026, 0        ]) """

# speed of ego-vehicle
""" data = np.array([0.22108925, 0.17686863, 0.13718772, 0,         0,        0.0710816,
 0.01722833, 0.,        0.03756493, 0.00634852, 0.00234893, 0.00719706,
 0,        0.02064882, 0.07588244, 0.03318329, 0.03560758, 0,
 0.02868358, 0.02909722, 0.03851518, 0.05809805, 0.00336888]) """

# focus distance
data = np.array([1.64741848e-01, 2.23047297e-01, 1.07095170e-01, 0.00000000e+00,
 0.00000000e+00, 7.93058262e-02, 2.07041303e-02, 2.17687544e-05,
 1.58696357e-02, 3.13834320e-02, 8.32960952e-04, 1.31899631e-02,
 0.00000000e+00, 7.43131695e-03, 3.69837162e-02, 4.25926100e-02,
 3.22464764e-02, 0.00000000e+00, 4.24944570e-02, 3.39297625e-02,
 3.97114514e-02, 1.08321399e-01, 9.67782432e-05])


# Create the y coordinates of the bar chart
y_pos = np.arange(len(data))

# Create a horizontal bar chart
plt.figure(figsize=(10, 8))
plt.barh(y_pos, data)

# Set the y-axis labels
plt.yticks(y_pos, ['Feature ' + str(i) for i in y_pos])

# Add x-axis and y-axis labels
plt.xlabel('Importance')
plt.ylabel('Features')

# Set the chart title
plt.title('Feature Importances')

# Show the chart
plt.show()

