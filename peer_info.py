'''
    #This is peer information for each peer
'''
from math import ceil

class peer_info:
    def __init__(self, info_hash, peer_id, num_pieces):
        self.info_hash = info_hash
        self.peer_id = peer_id
        self.opponent_peer_id = b''
        self.handshake_done = 0
        self.choke = 1
        self.interested = 0
        self.handshake_format = ">B19sQ20s20s"
        self.message_format = ">L"
        self.have_format = ">L"
        self.bitfield_format = ">"
        i = self.bitfield_length
        while i > 0:
            self.bitfield_format += "B"
            i -= 1
        self.ID_format = ">B"
        self.pstrlen = 19
        self.pstr = b"BitTorrent protocol"
        self.reserved = 0
        self.bitfield_length = int(ceil(num_pieces/8))