import matplotlib.pyplot as plt
from matplotlib import colors
import matplotlib as mpl
import numpy as np
import inspect
import cmath
import copy

def show_set(
        preset,
        frames,
        func,
        max_iterations,
        bound,
        x_map,
        y_map,
        resolution,
        colormap,
        cmap_max = 0,
        cmap_loop_scale = 0,
        cmap_loop_max = 2,
        cmap_loop_min = 1
    ):
    for frame in range(frames):
    
        calc_cmap_max = cmap_max == 0
        
        aspect_ratio = resolution[0] / resolution[1]
        x_domain = np.linspace(-1*max(aspect_ratio, 1), max(aspect_ratio, 1), resolution[0])
        y_domain = np.linspace(-1*max(1/aspect_ratio, 1), max(1/aspect_ratio, 1), resolution[1])
        
        print(f'Aspect ratio: {aspect_ratio} ( {max(x_domain)} : {max(y_domain)} )')
        
        ### code modified from wikipedia - https://en.wikipedia.org/wiki/Mandelbrot_set
        # Computing 2D array to represent the Mandelbrot set
        iteration_array = []
        for y1_i in range(len(y_domain)):
            y1 = y_domain[y1_i]
            print(f'Frame {frame+1}/{frames}: Computing row {y1_i+1}/{resolution[1]}')
            
            row = []
            for x1_i in range(len(x_domain)):
                x1 = x_domain[x1_i]
                # print(f'\tComputing pixel {x1_i+1}/{resolution[0]} of row {y1_i+1}/{resolution[1]}')
                
                if max_iterations(frame, x1, y1) > cmap_max and calc_cmap_max:
                    cmap_max = max_iterations(frame, x1, y1)
                
                x = x_map(frame, x1, y1, aspect_ratio)
                y = y_map(frame, x1, y1, aspect_ratio)
                
                c = complex(x, y)
                z = func(frame, c)
                for i in range(1, max_iterations(frame, x1, y1)+1):
                    if abs(z) >= bound(frame, x1, y1):
                        row.append(i)
                        break
                    else:
                        z = func(frame, c, z)
                else:
                    row.append(1)

            iteration_array.append(row)
        
        # loop colormap
        color_array = copy.deepcopy(iteration_array)
        if cmap_loop_scale > 0 and not calc_cmap_max:
            for row in color_array:
                for i in range(len(row)):
                    out_of_bounds = row[i] > cmap_max
                    while out_of_bounds and (row[i] > cmap_max or row[i] < cmap_loop_min):
                        if row[i] > cmap_max:
                            row[i] = cmap_max - (row[i] - cmap_max)*cmap_loop_scale
                        else:
                            row[i] = cmap_loop_min + (cmap_loop_min - row[i])*cmap_loop_scale

        # Plotting the data
        fig = plt.figure(frameon=False)
        ax = plt.Axes(fig, [0., 0., 1., 1.])
        fig.set_size_inches(resolution[0], resolution[1])
        ax.set_axis_off()
        ax.set_aspect('auto')
        fig.add_axes(ax)
        graph = ax.pcolormesh(x_domain, y_domain, color_array, cmap=colormap, vmin=1, vmax=cmap_loop_max)
        plt.savefig(f'pics/{preset+'_' if preset else ''}frame_{str(frame+1).zfill(len(str(frames)))}.png', dpi=1)
        # plt.show()