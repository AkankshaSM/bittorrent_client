from Tracker import *
from Peer import *
from urllib.request import urlopen, Request
from random import random
from numpy import uint64, uint32
class connection:

    def __init__(self, peer_id):
        self.peer_id = peer_id
        self.peer_list = []

    #Later use uploaded and downloaded variables from peer.py
    def start(self, torrent_reader, event, torrent, uploaded = 0, downloaded = 0) -> list:
        self.port = 6888     #RANGE IS 6881 TO 6889
        self.left = 100
        self.uploaded = uploaded
        self.downloaded = downloaded
        self.event = event
        self.connection_id = uint64(0x41727101980)
        self.transaction_id = uint32(random() * 32)
        print("Transaction_id: ", self.transaction_id)
        t = Tracker(torrent_reader.info_hash, self.peer_id, self.port, self.uploaded, self.left, self.downloaded, torrent_reader.tracker_list, self.connection_id, self.transaction_id, self.event)
        for tracker in torrent_reader.tracker_list:
            try:
                if "http" in tracker:
                    url = t.generate_HTTPurl(tracker)
                    print(url)
                    req = Request(url)
                    with urlopen(req) as response:
                        bhtml = response.read()
                        print("bhtml  = ", bhtml)
                    #joining the lists
                    self.peer_list.extend(t.generate_HTTP_peer_list(bhtml))
                    print(self.peer_list)
                #http_connection
                elif "udp" in tracker:
                    print(tracker)
                    self.peer_list.extend(t.UDP_connect(tracker))
                    print("peer list:", self.peer_list)
                    #udp connection
                else:
                    continue
            except Exception as e:
                print(e)
                continue
        if(len(self.peer_list) == 0):
            print("Sorry, could not get peer list")
            return []
        else:
            return self.peer_list
        #p = Peer(self.peer_list, torrent_reader.info_hash, self.peer_id)
    def half_way(self):

        pass
    def seeding(self):
        pass
    def stop(self):
        pass