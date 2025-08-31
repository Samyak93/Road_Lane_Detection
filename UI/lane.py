import numpy as np
import cv2
import math
import lane_detection

def get(file):
    stream = cv2.VideoCapture(file)

    # loop over frames from the video file stream
    while True:
        # grab the frame from the threaded video file stream
        (grabbed, image) = stream.read()

        # if the frame was not grabbed, then we have reached the end
        # of the stream
        if not grabbed:
            break
                
        #cv2.imshow("Frame", image)
        #cv2.waitKey(1)

        height, width, channels = image.shape
        # Convert to grayscale here.
        gray_image = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        cannyed_image = cv2.Canny(gray_image, 100, 200)

        region_of_interest_vertices = [
                    (0, height),
                    (width / 2, height / 2),
                    (width, height),
                ]

        # Moved the cropping operation to the end of the pipeline.
        cropped_image = lane_detection.region_of_interest(
                    cannyed_image,
                    np.array([region_of_interest_vertices], np.int32)
                )



        line_image = lane_detection.hough_lines(cropped_image,image, 6, (np.pi / 60), 160, 40, 80)
        #line_image = draw_lines(image, lines)
        cv2.imshow('Lane Detection',line_image)
        cv2.waitKey(50)
    cv2.destroyAllWindows()

