import requests

class EchoAPI:
    def __init__(self, base_url):
        self.base_url = base_url

    def echo_get(self, params):
        return requests.get(f'{self.base_url}/get', params=params)

    def echo_post(self, params):
        return requests.post(f'{self.base_url}/post', params=params)

    def echo_put(self, json):
        return requests.put(f'{self.base_url}/put', json=json)

    def echo_mismatch(self):
        return requests.post(f'{self.base_url}/put')