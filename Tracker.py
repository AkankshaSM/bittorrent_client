from urllib.parse import urlencode
from socket import *
from bencode import bencode, bdecode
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
            'transaction_id': self._transaction_id
        }
        return params

    def generate_HTTP_peer_list(self, http_seg) -> list:
        try:
            http_seg = bdecode(http_seg)
        except Exception as e:
            print("http_seg not bencoded; Mightbe html format", e)
            return []
        self.seeders = http_seg['complete']
        self.leechers = http_seg['incomplete']
        self.interval = http_seg['interval']
        b_peers = http_seg['peers']
        size = getsizeof(b_peers)
        format_str = self.create_format_str(">", size)
        try:
            segment = unpack(format_str[0], b_peers)
            self.peer_list = self.get_peer_list(0, format_str[1], segment)
        except Exception as e:
            print("unable to unpack peers ", e)
            return []
        return self.peer_list

    def generate_HTTPurl(self, tracker: str) -> str:
        tracker_params = self.get_HTTPdict()
        url = "{}?{}".format(tracker, urlencode(tracker_params))
        return url

    def UDP_connect(self, tracker: str) -> list:
        hostname = tracker.split(':')[1][2:]
        try:
            port = int(tracker.split(':')[2][0:4])
        except:
            port = int(tracker.split(':')[2][0:2])
        try:
            connect_addr = (gethostbyname(hostname), port)
        except Exception as e:
            print("Host name unresolvable", e)
            return []
        box = self.get_connection_box()
        try:
            sock = socket(AF_INET, SOCK_DGRAM)
        except Exception as e:
            print("58", e)
            return []
        sock.sendto(box, connect_addr)
        buffer, connect_addr = sock.recvfrom(1048)
        if(self.verify_box_connection(buffer)): #if True continue else return None
            box = self.get_announce_box()
            sock.sendto(box, connect_addr)
            data, connect_addr = sock.recvfrom(1048)
            sock.close()
            if not (self.verify_box_announce(data)):
                print("Couldn't verify the UDP box announce")
                return []
            return self.peer_list
        else:
            return []

    def get_connection_box(self):
        #box = pack(">QII", self._connection_id, 0, self._transaction_id)  #">" => Network Big Endian size = (33 byte), "Q" => unsigned long long (8 byte), "I" => unsigned int (4 bytes)
        box = pack(">Q", self._connection_id)
        box += pack(">I", 0)
        box += pack(">I", self._transaction_id)
        print("Type of connection box is: ", type(box))
        print("box:", box)
        return box

    def verify_box_connection(self, buffer) -> bool:
        try:
            packet = unpack(">IIQ", buffer)
        except Exception as e:
            print(e)
            return False
        if(int(packet[0]) == 0 and uint32(packet[1]) == self._transaction_id):
            self._connection_id_new = uint64(packet[2])
            return True
        else:
            return False

    def get_announce_box(self):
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
        return box

    def verify_box_announce(self, buffer):
        size = getsizeof(buffer) - 20
        format_str = self.create_format_str(">IIIII", size)
        try:
            segment = unpack(format_str[0], buffer)
        except Exception as e:
            print("124", e)
            return False
        #segmenting...
        if (segment[0] == 1 and uint32(segment[1]) == self._transaction_id):
            self.interval = segment[2]
            self.leechers = segment[3]
            self.seeders = segment[4]
            if (self.leechers == 0 and self.seeders == 0):
                return False
            self.peer_list = self.get_peer_list(5, format_str[1], segment)
            return True
        else:
            return False

    def create_format_str(self, format_str: str, size: int) -> tuple:
        group_str = "BBBBH"
        group_size = 6 #IH:(IP:Port) (4 + 2 = 6) bytes
        size -= 33
        counter = 0
        while size >= group_size:
            counter += 1
            format_str += group_str
            size -= group_size
        return (format_str, counter)

    def get_peer_list(self, i: int, num_peers: int, segment: tuple) -> []:
        peer_list = []
        while (num_peers > 0):
            ip = str(segment[i]) + "." + str(segment[i + 1]) + "." + str(segment[i + 2]) + "." + str(
                segment[i + 3])
            port = segment[i + 4]
            # item = ip + ":" + str(port)
            peer_list.append(ip)
            peer_list.append(port) #######################
            num_peers -= 1
            i += 5
        return peer_list

    def stopped(self):
        pass

    def completed(self):
        pass