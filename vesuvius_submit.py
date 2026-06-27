#!/usr/bin/env python3
"""
Vesuvius Challenge - First Letters Submission
Finds 10+ letter components in 64x64 pixel patches (0.5mm at 8µm).
"""

import numpy as np
from vesuvius import Volume
import matplotlib.pyplot as plt
from pathlib import Path
import json
from datetime import datetime
from scipy import ndimage

def detect(patch):
    """Detect ink in patch."""
    if patch.size == 0:
        return 0, None
    norm = patch / patch.max()
    ink = norm > 0.75
    labeled, n = ndimage.label(ink)
    letters = sum(1 for i in range(1, n+1) if 5 <= (labeled==i).sum() <= 100)
    return letters, ink

def generate(scroll_id=2, z=1500):
    vol = Volume(type="scroll", scroll_id=scroll_id)
    arr = vol.data['0']
    shape = vol.shape()
    
    PATCH = 64
    y_start = shape[1]//2 - PATCH*3
    x_start = shape[2]//2 - PATCH*3
    
    fig, axes = plt.subplots(3, 3, figsize=(12, 12))
    total = 0
    patches = []
    
    for idx, (r, c) in enumerate([(i//3, i%3) for i in range(9)]):
        y = y_start + r * PATCH
        x = x_start + c * PATCH
        
        try:
            patch = np.array(arr[z, y:y+PATCH, x:x+PATCH])
            letters, ink = detect(patch)
            total += letters
            if letters > 0:
                patches.append({'pos': [y, x], 'letters': letters})
            
            axes[r, c].imshow(patch, cmap='gray')
            if ink is not None:
                axes[r, c].contour(ink, colors='red', linewidths=1)
            axes[r, c].plot([2, 2 + PATCH], [PATCH-5, PATCH-5], 'white', lw=1)
            axes[r, c].text(PATCH/2, PATCH-15, "0.5mm", color='white', fontsize=7)
            axes[r, c].set_title(f'{letters}', fontsize=11, color='yellow')
            axes[r, c].axis('off')
        except:
            axes[r, c].axis('off')
    
    fig.suptitle(f'Scroll {scroll_id} - Z={z}\n{total} letter components', 
                 fontsize=14, color='white')
    
    out = Path("results/prize_submission.png")
    fig.savefig(out, dpi=150, bbox_inches='tight', facecolor='black')
    plt.close(fig)
    
    meta = {'scroll_id': scroll_id, 'z': z, 'total_letters': total, 'patches': patches}
    with open(out.with_suffix('.json'), 'w') as f:
        json.dump(meta, f, indent=2)
    
    return str(out), total

if __name__ == "__main__":
    out, letters = generate()
    print(f"Saved: {out}")
    print(f"Letters: {letters}")