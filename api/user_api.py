from common.requests_util import RequestsUtil

class UserApi:
    def __init__(self):
        self.req = RequestsUtil()

    def login(self, request, base_url):
        return self.req.send_request(**request, base_url=base_url)

    def identify(self, request, base_url):
        return self.req.send_request(**request, base_url=base_url)