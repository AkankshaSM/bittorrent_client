import os

from bencode import bencode, bdecode
from hashlib import sha1
from datetime import datetime
from math import ceil
"""
    This file have information of the torrent file:
    filename        <class 'str'>
    tracker_list    <class 'list'>
    comment         <class 'str'>
    created_by      <class 'str'>
    creation_date   <class 'str'>
    encoding        <class 'str'>
    name            <class 'str'>
    piece_length    <class 'int'>
    tot_length      <class 'int'>
    num_pieces      <class 'float'>
    file_hash       <class 'bytes'> #This is the hash of all the indivisual pieces indexed from 0 to (length/pieces-length - 1)
    info_hash       <class 'bytes'> #This is the hash of 'info' part in .torrent file, used to send it to a peer/tracker for checking if file exists
    
"""
class torrent_file_reader:
    def __init__(self):
        self.filename = ""
        self.tracker_list = []
        self.comment = ""
        self.created_by = ""
        self.creation_date = int()  # later try None or int()
        self.encoding = ""
        self.name = ""  # compulsory
        self.piece_length = int()  # compulsory
        self.tot_length = int()  # compulsory
        self.file_names = []  # [Path, length, Path, length, Path length]
        self.torrent_file = {}

    def read_info(self, filename):
        self.filename = filename
        file = open(filename, "rb")
        file_info = bdecode(file.read()) #This is a long ordered Dict in .torrent file

        self.file_hash = file_info['info']['pieces']  #This is the hash of all the indivisual pieces indexed from 0 to (length/pieces-length - 1)

        self.info_hash = sha1(bencode(file_info['info'])).digest()  #This is the hash of 'info' part in .torrent file, used to send it to a peer/tracker for checking if file exists

        self.tracker_list = [file_info['announce']]
        self.name = file_info['info']['name']  # compulsory
        self.piece_length = file_info['info']['piece length']  # compulsory
        try:
            for tracker in file_info['announce-list']:
                self.tracker_list.append(tracker[0])
            self.tracker_list = list(set(self.tracker_list)) #deleting duplicates
        except Exception as e:
            print(e)

        try:
            self.comment = file_info['comment']
        except Exception as e:
            print(e)

        try:
            self.created_by =  file_info['created by']
        except Exception as e:
            print(e)

        try:
            self.creation_date = datetime.fromtimestamp(file_info['creation date']).strftime("%B %d, %Y %I:%M%p")
        except Exception as e:
            print(e)

        try:
            self.encoding = file_info['encoding']
        except Exception as e:
            print(e)

        if 'files' in file_info['info']:
            for orderedDict in file_info['info']['files']:
                self.tot_length += orderedDict['length']
                self.file_names.extend([orderedDict['path'][0], orderedDict['length']])
        else:
            self.tot_length = file_info['info']['length']
            self.file_names.extend([self.name, self.tot_length])
        print("file_names::",self.file_names)

        self.num_pieces = int(ceil(self.tot_length / self.piece_length))
        print("tracker list: ", self.tracker_list, type(self.tracker_list))
        print("comment: ", self.comment, type(self.comment))
        print("created by: ", self.created_by, type(self.created_by))
        print("creation date: ", self.creation_date, type(self.creation_date))
        print("encoding: ", self.encoding, type(self.encoding))
        print("name: ", self.name, type(self.name))
        print("piece length: ", self.piece_length, type(self.piece_length))
        print("Size: ", self.tot_length, type(self.tot_length))
        print("Number of Chunks: ", self.num_pieces, type(self.num_pieces))




        file.close()
        assert (self.tot_length > 0)
        print("HHHEEERRE",self.tot_length)
        self.torrent_file = file_info
        return (file_info)