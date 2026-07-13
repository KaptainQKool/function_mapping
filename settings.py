import numpy as np
import cmath

preset = ''

# the number of images to generate
frames = 10

# func is a lambda function with two parameters:
#   c = coordinate on the plotted complex plane
#   z = recursive parameter, must have a default value
# extra parameter f = frame (0-indexed)
func = lambda f, c, z = (0+0j): z**2 + c

# all these are lambda functions of x and y
# (may return constants, but must still be lambda functions)
max_iterations = lambda f, x, y: 10000
bound = lambda f, x, y: 2
# ar = aspect ratio
# in these functions, either x or y is in the interval [-1, 1]
# the other one is in the interval [-ar, ar]
# the smaller dimension in the resolution is always [-1, 1]
x_map = lambda f, x, y, ar = 1: 2*x
y_map = lambda f, x, y, ar = 1: 2*y

# 4K 16:10 monitor = 3840x2400
resolution = [100, 100]
colormap = 'CMRmap'
# if set to 0, colormap max will just be
# largest max iterations calculated
colormap_max = 100
colormap_loop_max = 80
# if set to 0, colormap will not loop
# and everything > max will be set to
# the max value
# can't go above 1 for some reason
colormap_loop_scale = 0.1
# must not be greater than colormap max
colormap_loop_min = 10


### PRESETS
# any vars not defined in a preset will
# default to the value defined above
PRESETS = {
    'mandelbrot': {
        'frames': 1,
        'func': lambda f, c, z = (0+0j): z**2 + c,
        'max_iterations': lambda f, x, y: 10000,
        'bound': lambda f, x, y: 2,
        'x_map': lambda f, x, y, ar = 1: 2*x,
        'y_map': lambda f, x, y, ar = 1: 2*y,
        'resolution': [500, 500],
        'cmap_max': 100,
        'cmap_loop_max': 80,
        'cmap_loop_scale': 0.1,
        'cmap_loop_min': 10
    },
    
    'multibrots': {
        'frames': 50,
        'func': lambda f, c, z = (0+0j): z**(0.1*f+2) + c,
        'max_iterations': lambda f, x, y: 10000,
        'bound': lambda f, x, y: 2,
        'x_map': lambda f, x, y, ar = 1: 2*x,
        'y_map': lambda f, x, y, ar = 1: 2*y,
        'resolution': [500, 500],
        'cmap_max': 100,
        'cmap_loop_max': 80,
        'cmap_loop_scale': 0.1,
        'cmap_loop_min': 10
    },
    
    'mandelbrot_seahorse_valley_scroll': {
        'frames': 1,
        'func': lambda f, c, z = (0+0j): z**2 + c,
        'max_iterations': lambda f, x, y: 10000,
        'bound': lambda f, x, y: 2,
        'x_map': lambda f, x, y, ar = 1: -0.75 + (x**5)*0.3*(1.2**(3*(y - max(1/ar, 1)))),
        'y_map': lambda f, x, y, ar = 1: 0.8*(2.0**(y - max(1/ar, 1))),
        'resolution': [3840, 21300],
        'colormap': 'CMRmap',
        'cmap_max': 850,
        'cmap_loop_max': 750,
        'cmap_loop_scale': 0.1,
        'cmap_loop_min': 10
    },
    
    '': {
        'frames': frames,
        'func': func,
        'max_iterations': max_iterations,
        'bound': bound,
        'x_map': x_map,
        'y_map': y_map,
        'resolution': resolution,
        'colormap': colormap,
        'cmap_max': colormap_max,
        'cmap_loop_max': colormap_loop_max,
        'cmap_loop_scale': colormap_loop_scale,
        'cmap_loop_min': colormap_loop_min
    }
}