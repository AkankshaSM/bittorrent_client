class torrent_file_reader:
    def __init__(self):
        self.filename = ""
    def read(self, filename):
        self.filename = filename
        print(self.filename)