from math import ceil
NOT_REQUESTED = 0
DOWNLOADING = 1
DOWNLOADED = 2
class piece:
    block_size = 2 ** 14    #fixed
    def __init__(self, piece_id, piece_hash, piece_size):
        self.piece_id: int = piece_id
        self.piece_size: int = piece_size
        self.piece_hash: str = piece_hash
        self.num_blocks: int = int(ceil(float(piece_size) / piece.block_size))
        self.frequency = 0      # number of peers having this piece
        self.peer_id_list = []  # list of peer IDs which have this piece
        self.status = NOT_REQUESTED