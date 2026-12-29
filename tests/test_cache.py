import unittest
from unittest.mock import patch

from requests import Response

from src.api import app
from src.cache import cache
from src.chess_dot_com import ChessDotCom
from src.lichess import Lichess


def response(status_code):
    result = Response()
    result.status_code = status_code
    return result


class UpstreamCacheTest(unittest.TestCase):
    def test_retries_failed_requests_and_caches_success(self):
        for fetch in (
            ChessDotCom.get_profile_data,
            ChessDotCom.get_player_stats,
            Lichess.get_profile_data,
            Lichess.get_rapid_stats,
            Lichess.get_blitz_stats,
            Lichess.get_bullet_stats,
        ):
            with self.subTest(fetch=fetch.__qualname__), app.app_context():
                cache.clear()
                responses = [response(429), response(503), response(200)]
                with patch("requests.get", side_effect=responses) as get:
                    self.assertEqual(fetch("player").status_code, 429)
                    self.assertEqual(fetch("player").status_code, 503)
                    self.assertEqual(fetch("player").status_code, 200)
                    self.assertEqual(fetch("player").status_code, 200)
                    self.assertEqual(get.call_count, 3)
