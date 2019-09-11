import urllib
from threading import Thread
class Tracker:
    _EVENT_STARTED = 'started'
    _EVENT_COMPLETED = 'completed'
    _EVENT_EMPTY = ''
    _EVENT_STOPPED = 'stopped'

    _NEXT_EVENTS = {
        None: {_EVENT_STARTED},
        _EVENT_STARTED: {_EVENT_EMPTY, _EVENT_COMPLETED, _EVENT_STOPPED},
        _EVENT_EMPTY: {_EVENT_EMPTY, _EVENT_COMPLETED, _EVENT_STOPPED},
        _EVENT_COMPLETED: {_EVENT_STOPPED},
        _EVENT_STOPPED: {}
    }
    def __init__(self, info_hash, peer_id, port, uploaded, left, downloaded, event = None):
        self._info_hash = info_hash
        self._peer_id = peer_id
        self._port = port
        self._uploaded = uploaded
        self._left = left
        self._downloaded = downloaded
        self._event = event

    def get_dict(self):
        # event can be started, stopped or completed
        params = {
            'info_hash': self._info_hash,
            'peer_id': self._peer_id,
            'port': self._port,
            'uploaded': self._uploaded,
            'downloaded': self._downloaded,
            'left': self._left,
            'event': self._event,
            'compact': 1
        }
        return params

    def generate_url(self, tracker: str) -> str:
        tracker_params = tracker.get_dict()
        url = "{}?{}".format(tracker, urllib.parse.urlencode(tracker_params))
        return url

    def stopped(self):
        pass

    def completed(self):
        pass