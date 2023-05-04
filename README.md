
# imageAnalysis.py
## intro
This code is used to get the coverage percentage from a clear photo of a flex glued with a glass dummy.

1. The input file should be a photo cropped to leave only the glass dummy, and in the photo the parts with and without glue must be clearly separated. This could be achieved by taking a photo for the glued flex+glass from the side, with e.g. bright clear sky as background reflected in the glass. If the contrast is not good in the photo, the result will not be useful.
2. Using e.g. gimp, cut out only the glass dummy part, and make the picture rectangular
3. Specify these parameters in the code:
 - inputFolder
 - imgNames: this is a list, if there is only 1 photo to be analysed, one still need to specify it as an element in the list
 - outputFolder
 - threshold:  in the format [start, end, step]. End value is excluded. The code will produce binary photos with thresholds from start to end values, with an increment of the step value. The coverage, and the coverage that is corrected using the area of the flex size will be printed out in the terminal. TODO: save coverage in file.
 - optGreen: if you want to exclude any part of the image, paint it green (r, g, b = 0, 153, 0) in gimp, and include the word "green" in this option
 - optCorr: the picture should've been cut according to the edge of the glass dummy. If include the word "correct" in this option, the code corrects the coverage according to the nominal size of the glass dummy and the flex body. If using "green" mode, include both "correct" and "black" in this option

The code will go through all pixels in the photo, if the color in greyscale is above a certain threshold specified by the user, the code makes the pixelr,g,b=(255,255,255). If the pixel is below threshold, it makes it (0,0,0). Then by counting the number of black pixels and divide by the total number of pixels, the code gives the coverage. It also gives a corrected coverage value, since the photo should have been cut leaving only the glass dummy in the photo, but the coverage should be calculated with the size of the centre square of the flex.


### green screen
If you want to get the coverage of only part of the photo, mask the rest with green with RGB value (0,153,0), and set optGreen="green"

### theoretical coverage
If you enter the glue thickness, the function calculates the theoretical coverage, assuming flat surfaces. So this is intended only for glass+glass, glass+steel samples.
