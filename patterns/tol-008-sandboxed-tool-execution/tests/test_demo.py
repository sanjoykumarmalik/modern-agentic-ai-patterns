import unittest, json
from src.demo import run
from pathlib import Path
def read(p):
    return json.loads(Path(p).read_text())
cases = read('examples/input.json')
expected = read('examples/expected.json')
cfg = read('config.json')
class TestReplay(unittest.TestCase):
    pass
def replay(i):
    def test(self):
        self.assertEqual(run(cases[i], cfg), expected[i])
    return test
for i in range(len(cases)):
    setattr(TestReplay, 'test_case_%02d' % i, replay(i))

class Isolation(unittest.TestCase):
    def test_timeout(self):
        from unittest.mock import patch
        import subprocess
        with patch('src.demo.subprocess.run',side_effect=subprocess.TimeoutExpired('worker',1)):
            self.assertEqual(run(cases[0],cfg)['status'],'timeout')
    def test_missing_runner(self):
        from unittest.mock import patch
        with patch('src.demo.subprocess.run',side_effect=FileNotFoundError):
            self.assertEqual(run(cases[0],cfg)['status'],'isolated_failure')
    def test_mismatch(self):
        from unittest.mock import patch
        with patch('src.demo.subprocess.run') as mock:
            mock.return_value.stdout=b'14'
            self.assertEqual(run(cases[0],cfg)['status'],'mismatch')
    def test_no_spawn(self):
        from unittest.mock import patch
        with patch('src.demo.subprocess.run') as mock:
            for x in cases[4:]:
                run(x,cfg)
            mock.assert_not_called()
    def test_bad_config(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(seconds=0))
