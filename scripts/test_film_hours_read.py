import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock
import film_hours_read as reader


class FilmHours(unittest.TestCase):
    def setUp(self):
        self.example = json.loads((Path(__file__).parent / 'fixtures/film_hours_clean.json').read_text())

    def test_exact_unrounded_milliseconds(self):
        self.assertEqual(reader.totals(self.example), {'watchHours': 25.5626, 'views': 564})

    def test_live_since_published_video_totals(self):
        example = json.loads((Path(__file__).parent / 'fixtures/film_hours_since_publish_clean.json').read_text())
        self.assertEqual(reader.totals(example, 'K3N5lNolnPs'), {'watchHours': 25.4885, 'views': 570})
        self.assertEqual(reader.totals(example, 'anotherfilm'), {'watchHours': None, 'views': None})
        example['results'].append({'key': '0__TOTALS_SUMS_QUERY_KEY', 'value': {'metricColumns': [{'metric': {'type': 'EXTERNAL_VIEWS'}, 'counts': {'values': [999]}}]}})
        self.assertEqual(reader.totals(example, 'K3N5lNolnPs')['views'], 570)
        self.assertEqual(reader.totals(example, 'qfc6EBStOfo'), {'watchHours': 6.4839, 'views': 89})
        table = example['results'][0]['value']['resultTable']
        table['metricColumns'][1]['undefinedValueIndices'] = [0]
        self.assertIsNone(reader.totals(example, 'K3N5lNolnPs')['watchHours'])
        table['dimensionColumns'][0]['dimension']['type'] = 'NTH_HOUR'
        self.assertIsNone(reader.totals(example, 'K3N5lNolnPs')['views'])

    def test_missing_is_null_not_zero(self):
        self.assertEqual(reader.totals({}), {'watchHours': None, 'views': None})
        self.assertEqual(reader.totals({'primaryContent': {'metric': 'EXTERNAL_WATCH_TIME', 'total': 0}})['watchHours'], 0)

    def test_never_accepts_formatted_rounded_numbers(self):
        self.assertIsNone(reader.totals({'primaryContent': {'metric': 'EXTERNAL_VIEWS', 'total': '1.2K'}})['views'])

    def test_wrong_channel(self):
        page = Mock()
        page.evaluate.return_value = 'other-channel'
        self.assertFalse(reader.channel_matches(page, 'expected-channel'))
        page.goto.assert_not_called()
        with self.assertRaises(ValueError):
            reader.add_read({'channelId': 'other'}, 'expected', '2026-12-28T23:00:00Z', {})

    def test_the_channel_on_the_page_decides_not_the_port(self):
        slug = reader.channels.slugs()[-1]
        own, *rest = reader.ports(slug)
        self.assertEqual(own, reader.channels.studio_port(slug))
        self.assertTrue(rest)
        good = ('c', '2026-12-28T23:00:00Z', {'abcdefghijk': {'watchHours': 1.5, 'views': 2}})
        tried = []
        def window(port, channel_id, videos):
            tried.append(port)
            return good if port == rest[0] else None
        self.assertEqual(reader.collect(slug, window), good)
        self.assertEqual(tried, [own, rest[0]])
        empty = ('c', '2026-12-28T23:00:00Z', {'abcdefghijk': {'watchHours': None, 'views': None}})
        self.assertIsNone(reader.collect(slug, lambda *a: empty))

    def test_a_film_is_read_on_its_launch_evening(self):
        snapshot = {'videos': [{'id': 'old', 'privacy': 'public'}, {'id': 'held', 'privacy': 'private', 'publishAt': None},
                               {'id': 'new', 'privacy': 'private', 'publishAt': '2026-12-29T17:00:00Z'}]}
        at = lambda hour: reader.dt.datetime(2026, 12, 29, hour, tzinfo=reader.dt.timezone.utc)  # noqa: E731
        self.assertEqual(reader.out_now(snapshot, at(12)), ['old'])
        self.assertEqual(reader.out_now(snapshot, at(18)), ['old', 'new'])

    def test_busy_lock_does_not_enter_browser(self):
        with tempfile.TemporaryDirectory() as d:
            with reader.studio_lock(9999, Path(d)) as first:
                self.assertTrue(first)
                with reader.studio_lock(9999, Path(d)) as second:
                    self.assertFalse(second)
            with reader.studio_lock(9999, Path(d)) as third:
                self.assertTrue(third)

    def test_unchanged_figures_still_get_new_timestamp(self):
        films = {'abcdefghijk': reader.totals(self.example)}
        a = reader.add_read(None, 'channel', '2026-12-28T21:30:00Z', films)
        b = reader.add_read(a, 'channel', '2026-12-28T23:30:00Z', films)
        self.assertEqual(len(b['reads']), 2)
        self.assertEqual(b['reads'][0]['films'], b['reads'][1]['films'])

    def test_limit_and_chronology(self):
        old = {'channelId': 'c', 'reads': [{'readAt': f'{i:05}', 'films': {}} for i in range(401)]}
        result = reader.add_read(old, 'c', '00401', {})
        self.assertEqual(len(result['reads']), 400)
        self.assertEqual(result['reads'][0]['readAt'], '00002')

    def test_only_totals_query_not_chart_rows(self):
        payload = {'nodes': [
            {'key': '1__TOTALS_TIMELINE_QUERY_KEY', 'value': {'metricColumns': [{'metric': {'type': 'EXTERNAL_VIEWS'}, 'counts': {'values': [999]}}]}},
            {'key': '0__TOTALS_SUMS_QUERY_KEY', 'value': {'metricColumns': [
                {'metric': {'type': 'EXTERNAL_VIEWS'}, 'counts': {'values': ['564']}},
                {'metric': {'type': 'EXTERNAL_WATCH_TIME'}, 'millis': {'values': ['92025270']}}
            ]}}
        ]}
        self.assertEqual(reader.totals(payload), {'watchHours': 25.5626, 'views': 564})
        payload['nodes'][1]['value']['metricColumns'][0]['undefinedValueIndices'] = [0]
        self.assertIsNone(reader.totals(payload)['views'])

    def test_write_touches_only_hours(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            untouched = root / 'studio_read.json'
            untouched.write_text('unchanged')
            reader.write_read(root, Path('film_hours.json'), ('c', '2026-12-28T23:00:00Z', {}))
            self.assertEqual(untouched.read_text(), 'unchanged')
            self.assertEqual(set(p.name for p in root.iterdir()), {'film_hours.json', 'studio_read.json'})


if __name__ == '__main__':
    unittest.main()
