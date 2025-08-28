import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

def test_draw_arrows():
    fig, ax = plt.subplots(figsize=(4, 6))
    
    # Define node positions (vertical)
    nodes = {
        'A': (0, 0),
        'B': (0, -2),
        'C': (0, -4)
    }
    
    node_width = 3.5
    node_height = 0.5
    rounding_size = 0.2
    
    # Draw rectangles for nodes
    for label, (x, y) in nodes.items():
        rect = FancyBboxPatch(
            (x - node_width/2, y - node_height/2),
            node_width, node_height,
            boxstyle=f"round,rounding_size={rounding_size}",
            linewidth=1,
            edgecolor='black',
            facecolor='#B3E5FC',
            zorder=3
        )
        ax.add_patch(rect)
        ax.text(x, y, label, ha='center', va='center', fontsize=12, zorder=4)
    
    # Draw arrows manually with annotate
    arrowprops = dict(
        arrowstyle='-|>', color='red', lw=3, mutation_scale=30,
        shrinkA=0, shrinkB=0
    )
    
    ax.annotate('', xy=nodes['B'], xytext=nodes['A'], arrowprops=arrowprops, zorder=2)
    ax.annotate('', xy=nodes['C'], xytext=nodes['B'], arrowprops=arrowprops, zorder=2)
    
    ax.set_xlim(-4, 4)
    ax.set_ylim(-5, 1)
    ax.axis('off')
    plt.tight_layout()
    
    plt.savefig("test_arrows.png", dpi=600)
    plt.show()
    print("Test image saved as 'test_arrows.png'")

test_draw_arrows()
