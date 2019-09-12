from Tracker import *
class connection:

    def __init__(self):
        pass

    def start(self, torrent_reader, event):
        self.peer_id = "APPLE"
        self.port = 6881     #RANGE IS 6881 TO 6889
        self.left = 100
        self.uploaded = 0
        self.downloaded = 0
        self.event = event
        t = Tracker(torrent_reader.info_hash, self.peer_id, self.port, self.uploaded, self.left, self.downloaded, torrent_reader.tracker_list, self.event)
        print("start in connection after t")
        for tracker in torrent_reader.tracker_list:
            try:
                url = t.generate_url(tracker)
                if "http" in url:
                    print(url)
                    #http_connection
                elif "udp" in url:
                    print(url)
                    #udp connection
                else:
                    continue
                break;
            except Exception as e:
                print(e)
                continue

    def half_way(self):
        pass
    def seeding(self):
        pass
    def stop(self):
        pass