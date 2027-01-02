from http import HTTPStatus

from flask_caching import Cache
from requests import Response

cache = Cache()


def is_successful_response(response):
    return isinstance(response, Response) and response.status_code == HTTPStatus.OK
