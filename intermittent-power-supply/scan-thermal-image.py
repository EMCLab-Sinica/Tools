import csv
import sys

from PIL import Image
import numpy as np

# boundaries checked via GIMP
top = 0
bottom = 626
left = 0
right = 956
step = 0.001
power_height = 0.233

def quantized(val):
    return 

def main():
    im = Image.open(sys.argv[1])
    pixels = im.load()
    width, height = im.size

    csvfile = open('script-thermal.csv', 'w', newline='')
    writer = csv.writer(csvfile, delimiter=',',
                        quotechar='|', quoting=csv.QUOTE_MINIMAL)
    writer.writerow(['Step', 'Period', 'V(10/20V)', 'I(10/5A)'])

    num = 65*5+1
    x_points = np.linspace(left, right, num=num)
    time_points = np.linspace(0, 65, num=num)
    for idx, (time, x) in enumerate(zip(time_points, x_points)):
        x = round(x)
        cur_highest = top
        cur_lowest = bottom
        for y in range(height):
            r, g, b = pixels[x, y]
            # check black points only
            if r == 255 and g == 255 and b == 255:
                continue
            if y >= bottom or y <= top:
                continue
            if y > cur_highest:
                cur_highest = y
            if y < cur_lowest:
                cur_lowest = y
            print(x, y, cur_highest, cur_lowest)

        power = power_height - (cur_lowest - top) / (bottom - top) * power_height
        writer.writerow([idx+1, '0.2sec', '1', '{:.6f}'.format(1e-3*power)])

if __name__ == '__main__':
    main()
