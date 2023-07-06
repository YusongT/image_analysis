
import cv2
import matplotlib.pyplot as plt
import numpy as np
import argparse 

#------ ------ ------ ------
# This code helps crop and adjust images for perspective
# based on:
# https://stackoverflow.com/questions/22656698/perspective-correction-in-opencv-using-python
#------ ------ ------ ------

### function
def unwarp(img, src, dst, testing):
    h, w = img.shape[:2]
    # use cv2.getPerspectiveTransform() to get M, the transform matrix, and Minv, the inverse
    M = cv2.getPerspectiveTransform(src, dst)
    # use cv2.warpPerspective() to warp your image to a top-down view
    warped = cv2.warpPerspective(img, M, (w, h), flags=cv2.INTER_LINEAR)

    # testing modes
    if testing:
        print("Test mode: view and edit")
        f, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 10))
        f.subplots_adjust(hspace=.2, wspace=.05)
        ax1.imshow(img)
        x = [src[0][0], src[2][0], src[3][0], src[1][0], src[0][0]]
        y = [src[0][1], src[2][1], src[3][1], src[1][1], src[0][1]]
        ax1.plot(x, y, color='red', alpha=0.4, linewidth=3, solid_capstyle='round', zorder=2)
        ax1.set_ylim([h, 0])
        ax1.set_xlim([0, w])
        ax1.set_title('Original Image', fontsize=30)
        ax2.imshow(cv2.flip(warped, 1))
        ax2.set_title('Unwarped Image', fontsize=30)
        plt.show()
    else:
        print("Non-Test mode: returning image")
        return warped, M


#######
# main
#######
if __name__ == '__main__':

### get file
im = cv2.imread(inputFile)
# extract dimensions
w, h = im.shape[0], im.shape[1]
# We will first manually select the source points 
# we will select the destination point which will map the source points in
# original image to destination points in unwarped image
src = np.float32([(100,     1), # TL
                  (2150,  50), # TR
                  (1,    1650), # BL
                  (2250,  1700)]) # BR
# map original to new points
dst = np.float32([(0, 0), # TL
                  (1500, 0), # TR
                  (0, 1500), # BL
                  (1500, 1500)]) # BR
# do mapping
unwarp(im, src, dst, True)

# cv2.imshow("so", im)
# cv2.waitKey(0)[![enter image description here][1]][1]
# cv2.destroyAllWindows()


warp, M = unwarp(im, src, dst, False)
cv2.imwrite('name.jpg',warp)