
import cv2
import matplotlib.pyplot as plt
import numpy as np
import argparse 

#------ ------ ------ ------
# This code helps crop and adjust images for perspective - an alternative to using Gimp
# based on:
# https://stackoverflow.com/questions/22656698/perspective-correction-in-opencv-using-python
#------ ------ ------ ------

### standard inputs
def GetArgs(descStr=None):
    my_parser = argparse.ArgumentParser(description=descStr)
    # Add the arguments
    my_parser.add_argument('--file', '-f', type=str, help='input file')
    my_parser.add_argument('--outDir','-o', type=str, help='output directory')
    my_parser.add_argument('--tl','-tl', type=str, nargs='+', help='top left point')
    my_parser.add_argument('--tr','-tr', type=str, nargs='+', help='top right point')
    my_parser.add_argument('--bl','-bl', type=str, nargs='+', help='bottom left point')
    my_parser.add_argument('--br','-br', type=str, nargs='+', help='bottom right point')
    my_parser.add_argument('--testMode','-m', type=int, help='test mode option')
    
    args = my_parser.parse_args()
    return args

### function
def unwarp(img, src, testing):
    ### original dimenstions for plotting
    ho, wo = img.shape[:2]
    ### new dimensions for cropping
    maxX=int(max([s[0] for s in src]))
    minX=int(min([s[0] for s in src]))
    maxY=int(max([s[1] for s in src]))
    minY=int(min([s[1] for s in src]))
    print(f"Dimensions (x,y): {minX}:{maxX}, {minY}:{maxY}")
    img_crop=img[minY:maxY, minX:maxX]

    # cropped extents
    wc=maxX-minX
    hc=maxY-minY
    print(f"Extents (w,h): {wc}, {hc}")
    # transposed coordinates after cropping
    srcC=np.float32([(s[0]-minX,s[1]-minY) for s in src])
    dstC=np.float32([(0,0),(wc,0),(0,hc),(wc,hc)])

    # use cv2.getPerspectiveTransform() to get M, the transform matrix, and Minv, the inverse
    M = cv2.getPerspectiveTransform(srcC, dstC)
    # use cv2.warpPerspective() to warp your image to a top-down view
    warped = cv2.warpPerspective(img_crop, M, (wc, hc), flags=cv2.INTER_LINEAR)

    # testing modes
    if testing:
        print("Test mode: view and edit")
        f, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 10))
        f.subplots_adjust(hspace=.2, wspace=.05)
        ax1.imshow(img)
        x = [src[0][0], src[2][0], src[3][0], src[1][0], src[0][0]]
        y = [src[0][1], src[2][1], src[3][1], src[1][1], src[0][1]]
        ax1.plot(x, y, color='red', alpha=0.4, linewidth=3, solid_capstyle='round', zorder=2)
        ax1.set_ylim([ho, 0])
        ax1.set_xlim([0, wo])
        ax1.set_title('Original Image', fontsize=30)
        ax1.grid()
        ax2.imshow(cv2.flip(warped, 1))
        ax2.set_title('Unwarped Image', fontsize=30)
        print("Close window to proceed.")
        plt.show()
        return None, None
    else:
        print("Non-Test mode: returning image")
        return warped, M


#######
# main
#######
if __name__ == '__main__':

    args=GetArgs('image cropping')

    print("Read in arguments:\n",args)

    print("Settings:\n",args)
    inputFile='./someImage.jpg'
    if args.file!=None:
        inputFile=args.file
    print(f"\inputFile: {inputFile}")
	
    outputFolder='./'
    if args.outDir!=None:
        outputFolder=args.outDir
    print(f"\toutputFolder: {outputFolder}")

    testMode=True
    if args.testMode!=None:
        testMode=args.testMode
    print(f"\ttestMode: {testMode}")

    # top-left point
    tl=[100,1]
    if args.tl!=None:
        tl=args.tl
    # top-right point
    tr=[2150,50]
    if args.tr!=None:
        tr=args.tr
    # bottom-left point
    bl=[1,1650]
    if args.bl!=None:
        bl=args.bl
    # bottom-right point
    br=[2250,1700]
    if args.br!=None:
        br=args.br
			
	# cast as ints if required
    for k,v in {'tl':tl, 'tr':tr, 'bl':bl, 'br':br}.items():
        for t in range(0,len(v),1):
            try:
                v[t]=int(str(v[t]).replace(',',''))
            except:
                print(f"issue with point {k}[{t}]: {v[t]}")
                exit
        print(f"\t{k}: {v}")

    ### get file
    im = cv2.imread(inputFile)
    # extract dimensions
    w, h = im.shape[0], im.shape[1]
    # We will first manually select the source points 
    # we will select the destination point which will map the source points in
    # original image to destination points in unwarped image
    src = np.float32([(tl[0],tl[1]), # TL
                      (tr[0],tr[1]), # TR
                      (bl[0],bl[1]), # BL
                      (br[0],br[1])]) # BR
    # do mapping (testMode==True to check layout)
    warp, M = unwarp(im, src, testMode)

    # if testMode show comparison
    if testMode:
        # cv2.imshow("so", im)
        cv2.waitKey(0)#["comparison check"[1]][1]
        cv2.destroyAllWindows()
    ### output file (if not test)
    else:
        outFilePath=outputFolder
        if outFilePath[-1]!="/":
            outFilePath=outFilePath+"/"
        outFilePath=outFilePath+inputFile.split('/')[-1].replace('.','_output.')
        print(f"writing: {outFilePath}")
        cv2.imwrite(outFilePath,warp)
    