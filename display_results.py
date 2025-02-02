import os
import numpy as np
import matplotlib.pyplot as plt

results_dir = './results/numpy'

lst_data = os.listdir(results_dir)

lst_input = [f for f in lst_data if f.startswith('input')]
lst_label = [f for f in lst_data if f.startswith('label')]
lst_output = [f for f in lst_data if f.startswith('output')]

lst_input.sort()
lst_label.sort()
lst_output.sort()

id = 0

label = np.load(os.path.join(results_dir, lst_label[id]))
input = np.load(os.path.join(results_dir, lst_input[id]))
output = np.load(os.path.join(results_dir, lst_output[id]))

plt.subplot(131)
plt.imshow(input, cmap='gray')
plt.title('Input')

plt.subplot(132)
plt.imshow(label, cmap='gray')
plt.title('Label')

plt.subplot(133)
plt.imshow(output, cmap='gray')
plt.title('Output')

plt.show()
