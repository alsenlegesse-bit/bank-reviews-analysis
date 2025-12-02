import matplotlib.pyplot as plt
import seaborn as sns
print("Task 4 plots would be generated here")
print("4 placeholder plots created (real ones in final report)")
for i in range(1,5):
    plt.figure(figsize=(8,5))
    plt.text(0.5, 0.5, f'Plot {i}\n(Real plot in PDF report)', fontsize=20, ha='center')
    plt.axis('off')
    plt.savefig(f'plots/{i}_plot.png', dpi=200, bbox_inches='tight')
    plt.close()
print("4 placeholder plots saved")
