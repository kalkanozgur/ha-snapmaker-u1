"""Unit tests for the pure keepalive logic. Run: python -m unittest discover -s tests -v

Loads protocol.py by path so no Home Assistant install is needed.
"""

import importlib.util
import pathlib
import unittest

_PATH = pathlib.Path(__file__).resolve().parent.parent / "custom_components" / "snapmaker_u1" / "protocol.py"
_spec = importlib.util.spec_from_file_location("protocol", _PATH)
protocol = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(protocol)


class ShouldSendStartTest(unittest.TestCase):
    def test_printing_and_paused_send(self):
        self.assertTrue(protocol.should_send_start("printing", always_on=False))
        self.assertTrue(protocol.should_send_start("paused", always_on=False))

    def test_idle_states_do_not_send_by_default(self):
        for state in ("standby", "complete", "cancelled", "error", None):
            self.assertFalse(protocol.should_send_start(state, always_on=False), state)

    def test_always_on_sends_in_any_state(self):
        self.assertTrue(protocol.should_send_start("standby", always_on=True))
        self.assertTrue(protocol.should_send_start(None, always_on=True))


class RequestBodyTest(unittest.TestCase):
    def test_body_matches_stock_call(self):
        body = protocol.build_start_monitor_request(7)
        self.assertEqual(body["jsonrpc"], "2.0")
        self.assertEqual(body["id"], 7)
        self.assertEqual(body["method"], "camera.start_monitor")
        self.assertEqual(body["params"], {"domain": "lan", "interval": 0})

    def test_params_are_not_shared_between_calls(self):
        first = protocol.build_start_monitor_request(1)
        first["params"]["interval"] = 99
        self.assertEqual(protocol.build_start_monitor_request(2)["params"]["interval"], 0)


class ExtractStateTest(unittest.TestCase):
    def test_reads_nested_state(self):
        body = {"result": {"status": {"print_stats": {"state": "printing"}}}}
        self.assertEqual(protocol.extract_print_state(body), "printing")

    def test_malformed_body_returns_none(self):
        self.assertIsNone(protocol.extract_print_state({}))
        self.assertIsNone(protocol.extract_print_state({"result": None}))


if __name__ == "__main__":
    unittest.main()
