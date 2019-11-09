from Peer import *
from threading import Thread
from socket import *
class peerManager:
    def __init__(self, peer_list: [], peer_id: bytes, piece_bunch, pieces, progress, torrent_reader):
        peer_count = 0
        #dictionary of threads as socket:thread
        threads = {}
        self.info_hash = torrent_reader.info_hash
        self.peer_id = peer_id
        self.peer_list = peer_list
        self.no_peers = len(self.peer_list)
        self.num_pieces = torrent_reader.num_pieces
        self.pieces = pieces
        while peer_count < self.no_peers :
            self.peerHostName = peer_list[peer_count]
            self.peerPort = int(peer_list[peer_count + 1])
            peer_count += 2
            address = (self.peerHostName, self.peerPort)
            self.peerSocket = socket(AF_INET, SOCK_STREAM)  # TCP connection
            try:
                self.peerSocket.connect(address)
                threads[self.peerSocket] = Thread(target = handshake, args = (self.peerSocket, self.info_hash, self.peer_id, self.num_pieces, piece_bunch, self.pieces, progress, torrent_reader))
            except Exception as e:
                #check for timeout
                print("Timeout", e)
        # starting the threads and deleting threads whose handshake is unsuccessful
        #need to get rid of the threads properly
        for soc, t in threads.items():
            try:
                t.start()
            except Exception as e:
                print("Thread closing", e)
                soc.close()
                threads.pop(soc)

        #join
        print("Out of start because of getting choked..")
        return