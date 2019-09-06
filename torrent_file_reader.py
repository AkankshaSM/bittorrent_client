import bencode
class torrent_file_reader:
    def __init__(self):
        self.filename = ""
    def read(self, filename):
        self.filename = filename
        print(self.filename)
        file = open(filename, "rb")
        #print(bencode.decode(b'i1566324515e8:encoding5:UTF-84:infod6:lengthi21e'))
        print(bencode.decode(b'i12e'))
        print(bencode.bdecode(file.read()))
