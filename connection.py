from Tracker import *
from urllib.request import urlopen, Request
from random import random
from numpy import uint64, uint32
class connection:

    def __init__(self):
        pass

    def start(self, torrent_reader, event, uploaded = 0, downloaded = 0):
        self.peer_id = "APPLEAPPLEAPPLEAPPLE"
        self.port = 6881     #RANGE IS 6881 TO 6889
        self.left = 100
        self.uploaded = uploaded
        self.downloaded = downloaded
        self.event = event
        self.connection_id = uint64(0x41727101980)
        self.transaction_id = uint32(random() * 32)
        t = Tracker(torrent_reader.info_hash, self.peer_id, self.port, self.uploaded, self.left, self.downloaded, torrent_reader.tracker_list, self.connection_id, self.transaction_id, self.event)
        print("start in connection after t")
        for tracker in torrent_reader.tracker_list:
            try:
                if "http" in tracker:
                    url = t.generate_HTTPurl(tracker)
                    print(url)
                    req = Request(url)
                    with urlopen(req) as response:
                        html = response.read()
                        print(html)
                #http_connection
                elif "udp" in tracker:
                    html = t.UDP_connect(tracker)

                    print("ok")
                    #print(html)
                    #udp connection
                else:
                    continue
                break
            except Exception as e:
                print(e)
                continue

    def half_way(self):
        pass
    def seeding(self):
        pass
    def stop(self):
        pass