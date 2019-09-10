"""
    This file have information of the torrent file:
    tracker_index   0   <class 'int'> #To iterate tracker_index
"""
class Connection:
    def __init__(self):
        self.tracker_index = 0  # To iterate tracker_index
        self.connection = False #To know if connection is established or not
    def connect_tracker(self, tracker_list):
        for tracker in tracker_list:
            if "http" in tracker:
                print(tracker)
                serverHostName = tracker.split(":")[1]
                print(serverHostName)
                #connect to the tracker
                #if connection is successful
                #   then, self.connection = True
                #else
                #   self.connection = false
            elif "udp" in tracker:
                print(tracker)
                # connect to the tracker
                # if connection is successful
                #   then, self.connection = True
                # else
                #   self.connection = false
            else:
                #self.tracker_index += 1
                continue
            if self.connection == True:
                print("True")
                #Send info_hash
                #send
            if self.connection == False:
                #self.tracker_index += 1
                continue
"""
Or may be use aiohttp library
"""