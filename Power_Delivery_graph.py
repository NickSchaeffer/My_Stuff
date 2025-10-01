import numpy as np
import matplotlib.pyplot as plt

def PowerDelivery(RL0,RL1,VS,RS):
    RL = np.arange(RL0,RL1+2,2)
    PL = ((VS**2)*RL)/((RS+RL)**2)
    return RL,PL

RL,PL = PowerDelivery(80,120,50,100)

fig = plt.figure(figsize=(10,6), constrained_layout=True)
gs = fig.add_gridspec(1, 2, width_ratios=[2.2, 1.0])

ax = fig.add_subplot(gs[0,0])
ax.plot(RL, PL, 'b-o', label='Power Delivered')
ax.set_xlabel('Load Resistance $R_L$ (Ω)')
ax.set_ylabel('Power Delivered $P_L$ (W)')
ax.set_title('Power Delivered to Load vs Load Resistance')
ax.grid(True); ax.legend()

ax_tbl = fig.add_subplot(gs[0,1])
ax_tbl.axis('off')
table_data = [[f"{rl}", f"{p:.3f}"] for rl, p in zip(RL, PL)]
the_table = ax_tbl.table(cellText=table_data,
                         colLabels=["RL (Ω)","PL (W)"],
                         cellLoc='center',
                         loc='center')
the_table.scale(1, 1.4)
the_table.auto_set_font_size(False)
the_table.set_fontsize(8)

plt.show()
