"""Combined recall should use the current validated in-memory evidence index."""
import json
import pathlib
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import associative_memory as am


class CombinedRecallIndexTests(unittest.TestCase):
    def test_pending_correction_without_rescanning_unrelated_history(self):
        m = am.AssociativeMemory()
        m.observe('A', 'x', 'blue lamp', 'allow', 'first', 'old')
        m.consolidate(1)
        for i in range(300):
            m.observe('B', 'x', 'blue lamp', 'unrelated', 'other', str(i))
        m.observe('A', 'x', 'blue lamp', 'do not allow', 'correction', 'new',
                  kind='correction', supersedes=['old'])
        m.observe('A', 'x', 'blue lamp', 'maybe', 'guess', 'hyp', kind='hypothesis')
        for memory in (m, am.AssociativeMemory(json.loads(json.dumps(m.state)))):
            with patch.object(am, '_scope', wraps=am._scope) as scope:
                result = memory.recall('A', 'x', ' BLUE  LAMP ')
            self.assertEqual(scope.call_count, 1)
            self.assertEqual(result['answer'], 'do not allow')
            self.assertEqual(result['evidence_ids'], ['new'])
            archive = memory.recall('A', 'x', 'blue lamp', mode='archive')
            self.assertEqual(result, dict(archive, mode='combined'))
            result['candidates'][0]['sources'].append('injected')
            result['candidates'][0]['evidence_ids'].clear()
            self.assertEqual(memory.recall('A', 'x', 'blue lamp'),
                             dict(archive, mode='combined'))
            self.assertEqual(memory.recall('A', 'x', 'blue lamp', mode='consolidated')['answer'],
                             'allow')


if __name__ == '__main__':
    unittest.main()
