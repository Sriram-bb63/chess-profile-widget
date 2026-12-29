from flask_caching import Cache

cache = Cache()


def is_successful_response(response):
    return response.status_code == 200
