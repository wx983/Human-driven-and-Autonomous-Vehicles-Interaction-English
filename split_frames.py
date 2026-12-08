# -*- coding:utf-8 -*-


import numpy as np
import cv2
import os
import sys


def cut(video_file, target_dir):
    '''
    Split all files
    :param all_file: list of all files
    :param target_dir: folder to store images
    :return: no return
    '''

    cap = cv2.VideoCapture(video_file)  # Get a video
    isOpened = cap.isOpened  # Check whether it is opened
    # For a single video, create a folder named after the video filename
    temp = os.path.split(video_file)[-1]
    dir_name = temp.split('.')[0]

    single_pic_store_dir = os.path.join(target_dir, dir_name)
    if not os.path.exists(single_pic_store_dir):
        os.mkdir(single_pic_store_dir)


    i = 0
    while isOpened:

        i += 1

        (flag, frame) = cap.read()  # Read an image

        fileName = 'image' + str(i) + ".jpg"
        if (flag == True):
            # The following three lines perform rotation
            #frame = np.rot90(frame, -1)


            #print(fileName)
            # Set the save path
            save_path = os.path.join(single_pic_store_dir, fileName)
            #print(save_path)
            res = cv2.imwrite(save_path, frame, [cv2.IMWRITE_JPEG_QUALITY, 70])
            #print(res)
        else:
            break

    return single_pic_store_dir

# Frames per second is not specified in this program but is determined by the video itself; e.g., if CapCut exports at 30 fps, this split runs at 30 fps
if __name__ == '__main__':
    video_file = 'I:/HVAV场景实时录制视频_剪辑后的视频/test.mp4'
    target_dir = './'

    cut(video_file, target_dir)