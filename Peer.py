from socket import *
from threading import Thread
from struct import pack, unpack
class Peer:
    peer_count = 0
    def __init__(self, peer_list: [], info_hash: bytes, peer_id: bytes):
        print("Inside peer.py")
        self.info_hash = info_hash
        self.peer_id = peer_id
        self.peerHostName = peer_list[Peer.peer_count]
        self.peerPort = int(peer_list[Peer.peer_count + 1])
        self.peerSocket = socket(AF_INET, SOCK_STREAM)   #TCP connection
        print("Had a TCP socket assigned")
        self.peerSocket.connect((self.peerHostName, self.peerPort))
        print("Connection peer socket")
        self.handshake()
        print("Handshaked!")
        while True:
            shake = self.peerSocket.recv(2048)
            print("Shake is:", shake)

    def make_handshake(self):
        pstrlen = 19
        pstr = "BitTorrent protocol"
        reserved = 0
        info_hash = self.info_hash
        peer_id = self.peer_id
        message = chr(pstrlen).encode() + pstr.encode() + (8*chr(reserved)).encode() + info_hash + peer_id
        print("Message:", message)
        return message

    def handshake(self):
        print("About to shake hands")
        handshake = self.make_handshake()
        try:
            self.peerSocket.send(handshake)
            print("Handshaking successful")
        except Exception as e:
            print("Cannot handshake with the peer", e)
            return
