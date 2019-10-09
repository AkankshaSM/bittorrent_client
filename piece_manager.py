from piece import *

#call make_pieces before calling _load_files
class global_piece_manager:
    def __init__(self, torrent_reader):
        self.torrent = torrent_reader
        self.files = []

    def make_pieces(self, torrent_file):
        self.pieces = []
        for i in range(torrent_file.num_pieces):
            self.pieces.append(piece(i, torrent_file))
        return self.pieces

    def load_files(self):
        piece_offset = 0
        piece_size_used = 0
        length = len(self.torrent.file_names)
        for f in range(length):
            if f % 2 != 0:
                continue
            current_size_file = self.torrent.file_names[f + 1]
            file_offset = 0
            while current_size_file > 0:
                id_piece = int(piece_offset / self.torrent.piece_length)
                piece_size = self.pieces[id_piece].piece_size - piece_size_used
                if current_size_file - piece_size < 0:
                    file = {"length": current_size_file,
                            "idPiece": id_piece,
                            "fileOffset": file_offset,
                            "pieceOffset": piece_size_used,
                            "path": self.torrent.file_names[f]
                            }
                    piece_offset += current_size_file
                    file_offset += current_size_file
                    piece_size_used += current_size_file
                    current_size_file = 0
                else:
                    current_size_file -= piece_size
                    file = {"length": piece_size,
                            "idPiece": id_piece,
                            "fileOffset": file_offset,
                            "pieceOffset": piece_size_used,
                            "path": self.torrent.file_names[f]
                            }
                    piece_offset += piece_size
                    file_offset += piece_size
                    piece_size_used = 0
                self.files.append(file)
        return self.files

    # While calling the function, pass sourceFile for debugging purpose
    def write_piece_on_disk(self, data, index, sourceFile):
        print("Saving...", file=sourceFile)
        print("Self.files = ", self.files, file=sourceFile)
        for File in self.files:
            path_file = File["path"]
            file_offset = File["fileOffset"]
            piece_offset = File["pieceOffset"]
            length = File["length"]
            piece_id = File["idPiece"]
            if piece_id != index:
                continue
            try:
                print("File created!", file=sourceFile)
                f = open(path_file, 'r+b')  # Already existing file
            except IOError:
                print("opend for writing!", file=sourceFile)
                f = open(path_file, 'wb')  # New file
            except Exception:
                print("Cannot write to file", file=sourceFile)
                return
            f.seek(file_offset)
            f.write(data[piece_offset:piece_offset + length])
            f.close()


class piece_manager:
    def __init__(self, torrent_reader):
        self.torrent = torrent_reader

    def rarest_first(self, pieces, peer_id):
        freq_list = []
        #min_freq = 500
        for piece in pieces:
            if piece.frequency != 0:
                freq_list.append(piece.frequency)
        freq_list.sort()
        while len(freq_list):
            min_freq = freq_list[0]
            for piece in pieces:
                if piece.frequency == min_freq and piece.status == NOT_REQUESTED and peer_id in piece.peer_id_list:
                    piece.status = DOWNLOADING
                    return piece
            del freq_list[0]
        return None
