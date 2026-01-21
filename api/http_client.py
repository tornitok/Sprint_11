from requests import Session
import requests


class HTTPClient:

    def __init__(self, session: Session, endpoint):
        self.session = session
        self.endpoint = endpoint

    def get(self, *args, **kwargs):
        response = self.session.get(*args, **kwargs)
        return response

    def post(self, *args, **kwargs):
        response = self.session.post(*args, **kwargs)
        return response

    def post_multipart(self, url, headers, data):
        response = requests.post(url, headers=headers, data=data, files={'_dummy': ('', '')})
        return response

    def patch(self, *args, **kwargs):
        response = self.session.patch(*args, **kwargs)
        return response

    def patch_multipart(self, url, headers, data):
        response = requests.patch(url, headers=headers, data=data, files={'_dummy': ('', '')})
        return response

    def delete(self, *args, **kwargs):
        response = self.session.delete(*args, **kwargs)
        return response

