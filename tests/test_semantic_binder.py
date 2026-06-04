import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.semantic_binder import SemanticBinder


class TestSemanticBinder(unittest.TestCase):

    def setUp(self):
        self.binder = SemanticBinder()
        self.mock_api_key = "sk_test_12345"

    def test_unsupported_service_rejection(self):
        with self.assertRaises(ValueError) as context:
            self.binder.execute_dynamic_call(
                "FakeService", "doSomething", {}, self.mock_api_key
            )
        self.assertIn("is not recognized", str(context.exception))

    def test_unsupported_action_rejection(self):
        with self.assertRaises(ValueError) as context:
            self.binder.execute_dynamic_call(
                "Stripe", "invalidAction", {}, self.mock_api_key
            )
        self.assertIn("is not supported", str(context.exception))

    def test_code_injection_bridge(self):
        raw_code = "const result = await Utah.Stripe.charge(payload);"
        processed_code = self.binder.inject_binder_bridge(raw_code)
        self.assertIn("utah_internal_call('Stripe', 'charge'", processed_code)
        self.assertNotIn("Utah.Stripe.charge", processed_code)

    def test_sendgrid_bridge_injection(self):
        raw_code = "await Utah.SendGrid.sendSMS({ to: '+1', body: 'hi' });"
        processed = self.binder.inject_binder_bridge(raw_code)
        self.assertIn("utah_internal_call('SendGrid', 'sendSMS'", processed)

    def test_register_services_in_code(self):
        code = "Utah.Stripe.charge(50); Utah.Twilio.sendSMS({});"
        services = self.binder.register_services_in_code(code)
        self.assertEqual(
            services, [("Stripe", "charge"), ("Twilio", "sendSMS")]
        )

    def test_pre_resolve_dry_run_skips_network(self):
        code = "const r = Utah.Stripe.charge({ amount: 500 });"
        processed, cache = self.binder.pre_resolve_calls(
            code, self.mock_api_key, dry_run=True
        )
        self.assertIn("utah_internal_call", processed)
        self.assertIn("Stripe.charge", cache)
        self.assertEqual(cache["Stripe.charge"]["status"], "simulated")

    @patch("urllib.request.urlopen")
    def test_execute_dynamic_call_success(self, mock_urlopen):
        mock_response = unittest.mock.MagicMock()
        mock_response.read.return_value = b'{"id": "ch_123"}'
        mock_response.__enter__ = lambda s: mock_response
        mock_response.__exit__ = lambda *a: None
        mock_urlopen.return_value = mock_response

        result = self.binder.execute_dynamic_call(
            "Stripe", "charge", {"amount": 50}, self.mock_api_key
        )
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["data"]["id"], "ch_123")


if __name__ == "__main__":
    unittest.main()
