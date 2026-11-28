# Parsing figures from "Optimal Checkpointing for Secure Intermittently-Powered IoT Devices"

import csv
import sys

from PIL import Image
import numpy as np

# boundaries checked via GIMP
top = 84  # Use the highest point instead of the axis to skip grids
bottom = 345
left = 221
right = 1509
step = 1

def quantized(val):
    return 

def main():
    im = Image.open(sys.argv[1])
    pixels = im.load()
    width, height = im.size

    csvfile = open('script-rf.csv', 'w', newline='')
    writer = csv.writer(csvfile, delimiter=',',
                        quotechar='|', quoting=csv.QUOTE_MINIMAL)
    writer.writerow(['Step', 'Period', 'V(10/20V)', 'I(10/5A)'])

    num = 60*5+1
    x_points = np.linspace(left, right, num=num)
    time_points = np.linspace(0, 60, num=num)
    for idx, (time, x) in enumerate(zip(time_points, x_points)):
        x = round(x)
        cur_highest = top
        cur_lowest = bottom
        for y in range(height):
            r, g, b = pixels[x, y]
            # check black points only
            if r == 255 and g == 255 and b == 255:
                continue
            if y >= bottom or y <= top or y in (136, 137):
                continue
            if y > cur_highest:
                cur_highest = y
            if y < cur_lowest:
                cur_lowest = y

        power = 25 - round((cur_lowest - top) / (bottom - top) * (25/step)) * step
        cur_lowest_quantized = (25 - power) / 25 * (bottom - top) + top
        print('{:.1f}'.format(time), power)
        print(x, cur_lowest, cur_lowest_quantized, '{:.2f}'.format(abs(cur_lowest - cur_lowest_quantized)))
        writer.writerow([idx+1, '0.2sec', '1', 1e-3*power])

if __name__ == '__main__':
    main()
