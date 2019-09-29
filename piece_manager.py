from piece import *


class piece_manager:
    def __init__(self):
        pass
    def make_pieces(self, torrent_file):
        self.file_hash = torrent_file.file_hash
        self.piece_length = torrent_file.piece_length
        self.pieces = []
        for i in range(torrent_file.num_pieces):
            self.pieces.append(piece(i, self.file_hash[i], self.piece_length))
        ##change for last piece
        return self.pieces

    def rarest_first(self, pieces, peer_id):
        freq_list = []
        #min_freq = 500
        for piece in pieces:
            if piece.frequency != 0:
                freq_list.append(piece.frequency)
        freq_list.sort()
        while not len(freq_list):
            min_freq = freq_list[0]
            for piece in pieces:
                if piece.frequency == min_freq and piece.status == NOT_REQUESTED and peer_id in piece.peer_id_list:
                    return piece
            del freq_list[0]
        return None
