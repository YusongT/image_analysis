import numpy as np
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont



img = Image.open('D:/3Dokumente/Studium/Goettingen/Promotion/Pixelarbeit/Pictures/NewStencil/Bearbeitet/2ndtryglass25um/SAM_1807.jpg') #, cv2.IMREAD_GRAYSCALE)
#print(img.size)
#print(img.mode)
grayimg = img.convert('L')
#grayimg.show()
#print(grayimg.mode)
# font = ImageFont.truetype(<font-file>, <font-size>)
#font = ImageFont.truetype("sans-serif.ttf", 16)


def binarize(image_to_transform, threshold):
    # now, lets convert that image to a single greyscale image using convert()
    output_image=image_to_transform.convert("L")
    # the threshold value is usually provided as a number between 0 and 255, which
    # is the number of bits in a byte.
    # the algorithm for the binarization is pretty simple, go through every pixel in the
    # image and, if it's greater than the threshold, turn it all the way up (255), and
    # if it's lower than the threshold, turn it all the way down (0).
    # so lets write this in code. First, we need to iterate over all of the pixels in the
    # image we want to work with
    #
    # We also want to know the percentage that is black
    whitepixel = 0
    blackpixel = 0
    leftcut = 0.0#0.09 
    rightcut = 0.0#0.17 #0.16 for with vac picture
    uppercut = 0.12 #0.26 #0.17 values for larger area
    lowercut = 0.12#0.27 #0.25 for with vac picture, 0.19 values for larger area
    for x in range(round(leftcut*output_image.width), round((1-rightcut)*output_image.width)):
        for y in range(round(uppercut*output_image.height), round((1-lowercut)*output_image.height)):
            # for the given pixel at w,h, lets check its value against the threshold
            if output_image.getpixel((x,y))< threshold: #note that the first parameter is actually a tuple object
                # lets set this to zero
                blackpixel += 1
                output_image.putpixel( (x,y), 0 )
            else:
                # otherwise lets set this to 255
                whitepixel += 1
                output_image.putpixel( (x,y), 255 )
    percentage_black = blackpixel/(blackpixel+whitepixel)*100
    print(percentage_black)
    ImageDraw.Draw(output_image).text((100, 80),"Glue coverage = "+str(round(percentage_black))+'%',fill='blue')
    #now we just return the new image
    output_image.show()
    output_image.save('1807.jpg')    

binarize(img, 110) #130#140 for picture with vacuum





