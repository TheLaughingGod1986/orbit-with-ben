"""J6145 negative control: run the regression's frame check with the PR #2015 head b2d80669 credit entry
(seconds 74/30..141/30, mode "none": rounded enable + 25 fps -t loop). The check must FAIL (65/67)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import test_credit_overlay as t  # noqa: E402

t.b.credit_overlay = lambda png: (png, t.b.R02_CREDIT["start_frame"] / t.b.FPS,
                                  t.b.R02_CREDIT["end_frame_excl"] / t.b.FPS, "none")
suite = unittest.TestSuite([t.CreditOverlayFrameExact("test_credit_on_exactly_frames_74_to_140")])
res = unittest.TextTestRunner(verbosity=2).run(suite)
print("NEGATIVE_CONTROL", "FAILED_AS_EXPECTED" if res.failures else "UNEXPECTED_PASS")
sys.exit(0 if res.failures else 1)
