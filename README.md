
## imageAnalysis.py

This code is used to get the coverage percentage from a clear photo of a flex glued with a glass dummy.

The input file should be a photo cropped to leave only the glass dummy, and in the photo the parts with and without glue must be clearly separated. This could be achieved by taking a photo for the glued flex+glass from the side, with e.g. bright clear sky as background reflected in the glass. If the contrast is not good in the photo, the result will not be useful.

The code will go through all pixels in the photo, if the color in greyscale is above a certain threshold specified by the user, the code makes the pixelr,g,b=(255,255,255). If the pixel is below threshold, it makes it (0,0,0). Then by counting the number of black pixels and divide by the total number of pixels, the code gives the coverage. It also gives a corrected coverage value, since the photo should have been cut leaving only the glass dummy in the photo, but the coverage should be calculated with the size of the centre square of the flex.

Parameters to be specified:

1. inputFolder

2. imgNames: this is a list, if there is only 1 photo to be analysed, one still need to specify it as an element in the list.

3. outputFolder

4. threshold: 

In the format [start, end, step]. End value is excluded. The code will produce binary photos with thresholds from start to end values, with an increment of the step value. The coverage, and the coverage that is corrected using the area of the flex size will be printed out in the terminal. TODO: save coverage in file.

### green screen

If you want to get the coverage of only part of the photo, mask the rest with green with RGB value (0,153,0). In this case no correction will be done. 

### theoretical coverage
If you enter the glue thickness, the function calculates the theoretical coverage, assuming flat surfaces. So this is intended only for glass+glass, glass+steel samples.
