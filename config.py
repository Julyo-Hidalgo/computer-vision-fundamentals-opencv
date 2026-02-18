import os

IMG_DIR = 'img'
OUT_DIR = 'out'
VIDEO_DIR = 'video'
XML_DIR = 'xml'

os.makedirs(OUT_DIR, exist_ok=True)

def get_img_path(filename='trees.jpg'):
    return os.path.join(IMG_DIR, filename)

def get_video_path(filename='people.mp4'):
    return os.path.join(VIDEO_DIR, filename)

def get_xml_path(filename):
    return os.path.join(XML_DIR, filename)

def get_out_path(filename):
    return os.path.join(OUT_DIR, filename)
