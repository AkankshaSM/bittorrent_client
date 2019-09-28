from piece import *
class piece_manager:
    def _init__(self, torrent_file):
        self.file_hash = torrent_file.file_hash
        self.piece_length = torrent_file.piece_length
        self.pieces = []
        for i in range(torrent_file.num_pieces):
            self.pieces.append(piece(i, self.file_hash[i], self.piece_length))
        ##change for last piece
        return self.pieces

    def update(self):
        pass