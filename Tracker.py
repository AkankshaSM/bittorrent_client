import urllib
import socket
from struct import pack, unpack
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
        port = int(tracker.split(':')[2][0:4])
        connect_addr = (socket.gethostbyname(hostname), port)
        print(connect_addr)
        box = self.get_connection_box()
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.sendto(box, connect_addr)
        buffer, connect_addr = sock.recvfrom(1048)
        print(buffer)
        if(self.verify_box_connection(buffer)): #if True continue else return None
            #self.UDP_announce()
            print("Nice")
        else:
            return ""
        return

    def get_connection_box(self):
        box = pack("!q", self._connection_id)  #"!" => Network Big Endian, "q" => long long (8 byte), "i" => int (4 bytes)
        box += pack("!i", 0)
        box += pack("!i", self._transaction_id)
        return box

    def verify_box_connection(self, buffer):
        packet = unpack("!iiq", buffer)
        if(packet[0] == 0 and packet[1] == self._transaction_id):
            self._connection_id_new = packet[2]
            return True
        else:
            return False

    def stopped(self):
        pass

    def completed(self):
        pass