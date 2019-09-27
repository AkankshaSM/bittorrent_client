class peer_info:
    def __init__(self, info_hash, peer_id, num_pieces):
        self.info_hash = info_hash
        self.peer_id = peer_id
        self.opponent_peer_id = b''
        self.handshake_done = 0
        self.choke = 1
        self.interested = 0
        self.handshake_format = ">B19sQ20s20s"
        self.pstrlen = 19
        self.pstr = b"BitTorrent protocol"
        self.reserved = 0
        self.bitfield_length = int(num_pieces/8)