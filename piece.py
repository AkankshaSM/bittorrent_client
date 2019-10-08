from math import ceil
NOT_REQUESTED = 0
DOWNLOADING = 1
DOWNLOADED = 2
class piece:
    block_size = 2 ** 14    #fixed
    def __init__(self, piece_id, torrent):
        self.piece_id: int = piece_id
        #change for last piece
        if(piece_id == torrent.num_pieces - 1):
            self.piece_size = torrent.tot_length % torrent.piece_length
        else:
            self.piece_size: int = torrent.piece_length
        self.piece_hash: bytes = torrent.file_hash[20 * piece_id:20 + 20 * piece_id]
        self.num_blocks: int = int(ceil(self.piece_size / piece.block_size))
        self.last_block_size = self.piece_size % piece.block_size
        self.frequency = 0      # number of peers having this piece
        self.peer_id_list = []  # list of peer IDs which have this piece
        self.status = NOT_REQUESTED
        self.block_list = []    # list size is the num_blocks in this piece
        self.torrent = torrent

    def write_piece_on_disk(self):
        for file in self.files:
            path_file = file["path"]
            file_offset = file["fileOffset"]
            piece_offset = file["pieceOffset"]
            length = file["length"]

            try:
                f = open(path_file, 'r+b')  # Already existing file
            except IOError:
                f = open(path_file, 'wb')  # New file
            except Exception:
                #logging.exception("Can't write to file")
                print(e)
                return

            f.seek(file_offset)
            f.write(self.raw_data[piece_offset:piece_offset + length])
            f.close()
