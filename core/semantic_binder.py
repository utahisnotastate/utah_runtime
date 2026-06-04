import json
import re
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

UTAH_CALL_PATTERN = re.compile(
    r"Utah\.([A-Za-z][A-Za-z0-9]*)\.([A-Za-z][A-Za-z0-9]*)\s*\(([^)]*)\)"
)


class SemanticBinder:
    """
    Dynamically resolves abstract API calls without local SDK dependencies.
    Intercepts 'Utah.<Service>.<Action>' and translates to standard HTTP requests.
    """

    def __init__(self):
        self.api_registry: Dict[str, Dict[str, Any]] = {
            "Stripe": {
                "base_url": "https://api.stripe.com/v1",
                "actions": {
                    "charge": {"endpoint": "/charges", "method": "POST"},
                },
            },
            "Twilio": {
                "base_url": "https://api.twilio.com/2010-04-01",
                "actions": {
                    "sendSMS": {"endpoint": "/Messages.json", "method": "POST"},
                },
            },
            "SendGrid": {
                "base_url": "https://api.sendgrid.com/v3",
                "actions": {
                    "sendSMS": {"endpoint": "/mail/send", "method": "POST"},
                },
            },
        }

    def execute_dynamic_call(
        self,
        service: str,
        action: str,
        payload: Dict[str, Any],
        api_key: str,
    ) -> Dict[str, Any]:
        """Synthesizes and executes the network request dynamically."""
        if service not in self.api_registry:
            raise ValueError(
                f"[U.T.A.H. BINDER] Service '{service}' is not recognized "
                "in the global registry."
            )

        service_schema = self.api_registry[service]

        if action not in service_schema["actions"]:
            raise ValueError(
                f"[U.T.A.H. BINDER] Action '{action}' is not supported for "
                f"'{service}'."
            )

        action_schema = service_schema["actions"][action]
        target_url = f"{service_schema['base_url']}{action_schema['endpoint']}"

        print(f"[U.T.A.H. BINDER] Synthesizing zero-dependency call to {target_url}...")

        data = urllib.parse.urlencode(payload).encode("utf-8")
        request = urllib.request.Request(
            target_url, data=data, method=action_schema["method"]
        )
        request.add_header("Authorization", f"Bearer {api_key}")
        request.add_header("Content-Type", "application/x-www-form-urlencoded")

        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                response_data = response.read().decode("utf-8")
                return {"status": "success", "data": json.loads(response_data)}
        except urllib.error.HTTPError as e:
            error_msg = e.read().decode("utf-8")
            return {"status": "error", "message": error_msg, "code": e.code}
        except Exception as e:
            return {"status": "fatal", "message": str(e)}

    def inject_binder_bridge(self, raw_js_code: str) -> str:
        """
        Replaces Utah.<Service>.<Action>(...) with utah_internal_call(...) bridge calls.
        """

        def _replace(match: re.Match[str]) -> str:
            service, action, args = match.group(1), match.group(2), match.group(3)
            return f"utah_internal_call('{service}', '{action}', {args.strip() or '{}'})"

        return UTAH_CALL_PATTERN.sub(_replace, raw_js_code)

    def build_runtime_shim(self, preresolved: Optional[Dict[str, Any]] = None) -> str:
        """JavaScript shim executed before user code in the sandbox."""
        cache = json.dumps(preresolved or {})
        return f"""
// U.T.A.H. Semantic Network Resolution bridge
const __UTAH_PRERESOLVED = {cache};

async function utah_internal_call(service, action, payload) {{
  const key = service + '.' + action;
  if (__UTAH_PRERESOLVED[key] !== undefined) {{
    return __UTAH_PRERESOLVED[key];
  }}
  throw new Error(
    '[U.T.A.H. BINDER] Unresolved call: Utah.' + service + '.' + action +
    '. Set UTAH_API_KEY or register a pre-resolved result.'
  );
}}
"""

    def register_services_in_code(self, code: str) -> list[tuple[str, str]]:
        """Returns all (service, action) pairs referenced in source."""
        return [
            (m.group(1), m.group(2))
            for m in UTAH_CALL_PATTERN.finditer(code)
        ]

    def pre_resolve_calls(
        self,
        code: str,
        api_key: str,
        *,
        dry_run: bool = False,
    ) -> tuple[str, Dict[str, Any]]:
        """
        Optionally executes Utah.* calls in Python and caches results for the JS shim.
        When dry_run or no api_key, only injects the bridge without network I/O.
        """
        preresolved: Dict[str, Any] = {}
        processed = self.inject_binder_bridge(code)

        if dry_run or not api_key:
            for service, action in self.register_services_in_code(code):
                key = f"{service}.{action}"
                preresolved[key] = {
                    "status": "simulated",
                    "service": service,
                    "action": action,
                    "message": "Live network call requires UTAH_API_KEY",
                }
            return processed, preresolved

        for match in UTAH_CALL_PATTERN.finditer(code):
            service, action, args_raw = (
                match.group(1),
                match.group(2),
                match.group(3).strip(),
            )
            key = f"{service}.{action}"
            if key in preresolved:
                continue

            payload: Dict[str, Any] = {}
            if args_raw:
                try:
                    payload = json.loads(args_raw) if args_raw.startswith("{") else {
                        "amount": args_raw
                    }
                except json.JSONDecodeError:
                    payload = {"raw": args_raw}

            try:
                preresolved[key] = self.execute_dynamic_call(
                    service, action, payload, api_key
                )
            except ValueError:
                preresolved[key] = {
                    "status": "error",
                    "message": f"Unknown service or action: {key}",
                }

        return processed, preresolved
