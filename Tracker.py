import urllib
from socket import *
from struct import pack, unpack
from numpy import uint64, uint32
from sys import getsizeof
class Tracker:
    def __init__(self, info_hash, peer_id, port, uploaded, left, downloaded, tracker_list, connection_id, transaction_id, event = None):
        print("in tracker const")
        self._info_hash = info_hash
        self._peer_id = peer_id
        self._port = port
        self._uploaded = uploaded
        self._left = left
        self._downloaded = downloaded
        self._event = event
        self._connection_id = connection_id
        self._transaction_id = transaction_id

    def get_HTTPdict(self):
        # event can be started, stopped or completed
        params = {
            'info_hash': self._info_hash,
            'peer_id': self._peer_id,
            'port': self._port,
            'uploaded': self._uploaded,
            'downloaded': self._downloaded,
            'left': self._left,
            'event': self._event,
            'compact': 1
        }
        return params
    #Unnecessary method
    def get_UDPdict(self):
        # event can be started, stopped or completed
        params = {
            'connection_id': self._connection_id,
            'action': 0, #0 for connect
            'transaction_id': self._transaction_id,
        }
        return params

    def generate_HTTPurl(self, tracker: str) -> str:
        tracker_params = self.get_HTTPdict()
        url = "{}?{}".format(tracker, urllib.parse.urlencode(tracker_params))
        return url

    def UDP_connect(self, tracker: str):
        hostname = tracker.split(':')[1][2:]
        try:
            port = int(tracker.split(':')[2][0:4])
        except:
            port = int(tracker.split(':')[2][0:2])
        connect_addr = (gethostbyname(hostname), port)
        print(connect_addr)
        box = self.get_connection_box()
        sock = socket(AF_INET, SOCK_DGRAM)
        sock.sendto(box, connect_addr)
        buffer, connect_addr = sock.recvfrom(1048)
        print("buffer", buffer)
        if(self.verify_box_connection(buffer)): #if True continue else return None
            box = self.get_announce_box()
            sock.sendto(box, connect_addr)
            data, connect_addr = sock.recvfrom(1048)
            print(data)
            sock.close()
            if not (self.verify_box_announce(data)):
                print("Couldn't verify the UDP box announce")
                return ""
        else:
            print("Couldn't verify the UDP box connection")
            return ""
        return data

    def get_connection_box(self):
        #box = pack(">QII", self._connection_id, 0, self._transaction_id)  #">" => Network Big Endian, "Q" => unsigned long long (8 byte), "I" => unsigned int (4 bytes)
        box = pack(">Q", self._connection_id)
        box += pack(">I", 0)
        box += pack(">I", self._transaction_id)
        print("Size of box with >QII should be 16", getsizeof(box), type(box))
        return box

    def verify_box_connection(self, buffer):
        try:
            packet = unpack(">IIQ", buffer)
        except Exception as e:
            print(e)
            return False
        print(packet)
        if(int(packet[0]) == 0 and uint32(packet[1]) == self._transaction_id):
            self._connection_id_new = uint64(packet[2])
            return True
        else:
            return False

    def get_announce_box(self):
        try:
            box = pack(">Q", self._connection_id_new)
            box += pack(">I", 1) #action:: 0: none; 1: completed; 2: started; 3: stopped
            box += pack(">I", self._transaction_id)
            box += pack(">20s", self._info_hash)
            box += pack(">20s", self._peer_id)
            box += pack(">Q", self._downloaded)
            box += pack(">Q", self._left)
            box += pack(">Q", self._uploaded)
            box += pack(">I", 2) #event:: 0: none; 1: completed; 2: started; 3: stopped
            box += pack(">I", 0) #0 means uthe tracker will use IP of the sender of this UDP packet
            box += pack(">I", 0) #key
            box += pack(">I", 50) #num_want; -1 for default
            box += pack(">H", 8888)
        except Exception as e:
            print("111",e)
        return box

    def verify_box_announce(self, buffer):
        try:
            buf_size = getsizeof(buffer)
            size = buf_size
            group_size = 6 #IH:(IP:Port) (4 + 2 = 6) bytes
            size -= 53 # >IIIII (33 + 4 + 4 + 4 + 4 + 4 = 53) bytes
            format_str = ">IIIII"
            counter = 0
            while size >= group_size:
                counter += 1
                format_str += "BBBBH"
                size -= group_size
            segment = unpack(format_str, buffer)
            #segmenting...
            if (segment[0] == 1 and uint32(segment[1]) == self._transaction_id):
                self.interval = segment[2]
                self.leechers = segment[3]
                self.seeders = segment[4]
                if (self.leechers == 0 and self.seeders == 0):
                    return False
                self.peer_list = []
                i = 5
                while (counter > 0):
                    ip = str(segment[i]) + "." + str(segment[i + 1]) + "." + str(segment[i + 2]) + "." + str(
                        segment[i + 3])
                    port = segment[i + 4]
                    # item = ip + ":" + str(port)
                    self.peer_list.append(ip)
                    self.peer_list.append(str(port))
                    counter -= 1
                    i += 5
                print("peer list = ", self.peer_list)
                return True
            else:
                return False
        except Exception as e:
            print(e)
            return False

    def stopped(self):
        pass

    def completed(self):
        pass