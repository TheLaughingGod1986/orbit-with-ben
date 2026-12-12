"""REST/GraphQL parity at the final pre-push trust gate (no network)."""
import json
import unittest
from unittest.mock import patch

import chief_relay as cr


class RestMetadata(unittest.TestCase):
    def setUp(self):
        self.raw = dict(state='open', merged=False, draft=False,
                        head=dict(sha='a'*40, ref='work', repo=dict(name='y', full_name='x/y',
                                  fork=False, owner=dict(login='x'))),
                        base=dict(sha='b'*40, ref='main'), user=dict(login='x', type='User'),
                        changed_files=1, created_at='2026-12-01T00:00:00Z', mergeable=True,
                        mergeable_state='clean', merge_commit_sha='c'*40)
        self.runs = [dict(name='tests', status='completed', conclusion='success')]
        self.statuses = [dict(context='external', state='success')]

    def output(self, argv):
        if argv[1:3] == ['pr', 'view']:
            return None
        endpoint = argv[-1].split('?')[0]
        if endpoint.endswith('/pulls/1'):
            return json.dumps(self.raw)
        if endpoint.endswith('/check-runs'):
            return json.dumps([dict(check_runs=self.runs[:1]), dict(check_runs=self.runs[1:])])
        if endpoint.endswith('/status'):
            return json.dumps([dict(statuses=self.statuses)])
        self.fail(str(argv))

    def test_verdict_parity(self):
        cases = ['open', 'merged', 'fork', 'moved', 'red', 'pending', 'status-red', 'foreign', 'bot', 'base']
        for case in cases:
            with self.subTest(case=case):
                self.setUp()
                expected = dict(headRefOid='a'*40, state='OPEN', baseRefName='main',
                                author=dict(login='x', is_bot=False), isCrossRepository=False,
                                headRepository=dict(name='y'), headRepositoryOwner=dict(login='x'),
                                statusCheckRollup=[dict(name='tests', status='COMPLETED', conclusion='SUCCESS'),
                                                   dict(context='external', state='SUCCESS')])
                if case == 'merged':
                    self.raw['merged'] = True
                    self.raw['state'] = 'closed'
                    expected['state'] = 'MERGED'
                if case == 'fork':
                    self.raw['head']['repo']['fork'] = True
                    expected['isCrossRepository'] = True
                if case == 'moved':
                    self.raw['head']['sha'] = 'd'*40
                    expected['headRefOid'] = 'd'*40
                if case == 'red':
                    self.runs.append(dict(name='later-page', status='completed', conclusion='failure'))
                    expected['statusCheckRollup'].append(dict(conclusion='FAILURE'))
                if case == 'pending':
                    self.runs[0]['status'] = 'in_progress'
                    expected['statusCheckRollup'][0]['status'] = 'IN_PROGRESS'
                if case == 'status-red':
                    self.statuses[0]['state'] = 'failure'
                    expected['statusCheckRollup'][1]['state'] = 'FAILURE'
                if case == 'foreign':
                    self.raw['user']['login'] = 'other'
                    expected['author']['login'] = 'other'
                if case == 'bot':
                    self.raw['user']['type'] = 'Bot'
                    expected['author']['is_bot'] = True
                if case == 'base':
                    self.raw['base']['ref'] = 'other'
                    expected['baseRefName'] = 'other'
                with patch.object(cr, '_out', return_value=json.dumps(expected)):
                    graphql = cr.final_merge_problem('x/y', 1, 'a'*40)
                with patch.object(cr, '_out', side_effect=self.output):
                    rest = cr.final_merge_problem('x/y', 1, 'a'*40)
                self.assertEqual(rest, graphql)
                self.assertEqual(bool(rest), case != 'open')

    def test_missing_identity_and_checks_fail_closed(self):
        for missing in ('repo', 'type', 'fork', 'checks', 'status'):
            with self.subTest(missing=missing):
                self.setUp()
                if missing == 'repo':
                    self.raw['head']['repo'] = None
                elif missing == 'type':
                    del self.raw['user']['type']
                elif missing == 'fork':
                    del self.raw['head']['repo']['fork']
                def output(argv):
                    if missing == 'checks' and '/check-runs?' in argv[-1]:
                        return None
                    if missing == 'status' and '/status?' in argv[-1]:
                        return '{}'
                    return self.output(argv)
                with patch.object(cr, '_out', side_effect=output):
                    self.assertTrue(cr.final_merge_problem('x/y', 1, 'a'*40))

    def test_all_fields_and_merged_commit(self):
        self.raw.update(merged=True, state='closed')
        with patch.object(cr, '_out', side_effect=self.output):
            pr = cr._pr_meta('x/y', 1)
        self.assertEqual(set(pr), set(cr.PR_FIELDS.split(',')))
        self.assertEqual(pr['mergeCommit'], dict(oid='c'*40))
        self.assertEqual(pr['headRepository']['nameWithOwner'], 'x/y')
        self.assertEqual(pr['mergeStateStatus'], 'CLEAN')


if __name__ == '__main__':
    unittest.main()
