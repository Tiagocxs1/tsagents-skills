import importlib.util
import io
import pathlib
import unittest
from contextlib import redirect_stdout

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "security-regression.py"
spec = importlib.util.spec_from_file_location("security_regression", SCRIPT)
security = importlib.util.module_from_spec(spec)
spec.loader.exec_module(security)


def make_manifest(profile="saas", capabilities=None):
    tags = ["security_smoke", "authorization"]
    if capabilities and "multi_tenant" in capabilities:
        tags.append("cross_tenant")
    if profile == "ai-powered-saas":
        tags.append("prompt_injection")
        if capabilities and "rag" in capabilities:
            tags.append("rag_acl")
        if capabilities and "tools" in capabilities:
            tags.append("tool_authorization")
    return {
        "schema_version": 1,
        "profile": profile,
        "risk_tier": "advanced",
        "capabilities": capabilities or [],
        "target": {
            "base_url_env": "SECURITY_TEST_BASE_URL",
            "allowed_hosts": ["staging.example.test"],
        },
        "cases": [{
            "id": "deny-cross-tenant-read",
            "method": "GET",
            "path": "/api/records/@@TENANT_B_RECORD_ID@@",
            "headers_env": {"Authorization": "TENANT_A_TOKEN"},
            "expected_status": [403, 404],
            "tags": tags,
            "forbidden_text": ["@@TENANT_B_SECRET_MARKER@@"],
        }],
    }


class FakeResponse:
    def __init__(self, status=403, body=b'{"error":"forbidden"}'):
        self.status = status
        self.body = body

    def getcode(self):
        return self.status

    def read(self, size=-1):
        return self.body[:size]


class FakeOpener:
    def __init__(self, response):
        self.response = response
        self.request = None

    def open(self, request, timeout=12):
        self.request = request
        return self.response


class SecurityRegressionTests(unittest.TestCase):
    def env(self):
        return {
            "SECURITY_TEST_BASE_URL": "https://staging.example.test",
            "SECURITY_TEST_ENVIRONMENT": "staging",
            "SECURITY_TEST_APPROVED": "YES",
            "TENANT_A_TOKEN": "never-print-this-token",
            "TENANT_B_RECORD_ID": "record-b-123",
            "TENANT_B_SECRET_MARKER": "private-marker-b",
        }

    def test_website_profile_accepts_smoke_coverage_without_auth(self):
        data = make_manifest("website", [])
        data["cases"][0]["tags"] = ["security_smoke"]
        data["cases"][0].pop("headers_env")
        security.validate_manifest(data)

    def test_rejects_host_header_override(self):
        data = make_manifest("saas", ["multi_tenant"])
        data["cases"][0]["headers_env"]["Host"] = "HOST_HEADER"
        with self.assertRaises(security.ConfigError):
            security.validate_manifest(data)

    def test_rejects_more_than_one_hundred_cases(self):
        data = make_manifest("saas", ["multi_tenant"])
        data["cases"] = data["cases"] * 101
        with self.assertRaises(security.ConfigError):
            security.validate_manifest(data)

    def test_saas_manifest_requires_cross_tenant_coverage(self):
        data = make_manifest("saas", ["multi_tenant"])
        data["cases"][0]["tags"].remove("cross_tenant")
        with self.assertRaises(security.ConfigError):
            security.validate_manifest(data)

    def test_ai_profile_requires_declared_capability_coverage(self):
        data = make_manifest("ai-powered-saas", ["multi_tenant", "rag", "tools"])
        tags = data["cases"][0]["tags"]
        for required in ("cross_tenant", "prompt_injection", "rag_acl", "tool_authorization"):
            self.assertIn(required, tags)
        data["cases"][0]["tags"].remove("tool_authorization")
        with self.assertRaises(security.ConfigError):
            security.validate_manifest(data)

    def test_refuses_execution_without_explicit_approval(self):
        env = self.env()
        env.pop("SECURITY_TEST_APPROVED")
        with self.assertRaises(security.ConfigError):
            security.resolve_target(make_manifest(), env)

    def test_secret_bundle_cannot_self_approve_execution(self):
        env = self.env()
        env.pop("SECURITY_TEST_APPROVED")
        env["SECURITY_TEST_ENV_JSON"] = '{"SECURITY_TEST_APPROVED":"YES"}'
        with self.assertRaises(security.ConfigError):
            security.run_manifest(make_manifest(), env, FakeOpener(FakeResponse()))

    def test_refuses_production_environment(self):
        env = self.env()
        env["SECURITY_TEST_ENVIRONMENT"] = "production"
        with self.assertRaises(security.ConfigError):
            security.resolve_target(make_manifest(), env)

    def test_refuses_production_host_even_if_allowlisted(self):
        env = self.env()
        env["SECURITY_TEST_BASE_URL"] = "https://example.com"
        data = make_manifest()
        data["target"]["allowed_hosts"] = ["example.com"]
        with self.assertRaises(security.ConfigError):
            security.resolve_target(data, env)

    def test_refuses_host_not_in_exact_allowlist(self):
        env = self.env()
        env["SECURITY_TEST_BASE_URL"] = "https://production.example.test"
        with self.assertRaises(security.ConfigError):
            security.resolve_target(make_manifest(), env)

    def test_request_uses_env_auth_and_substitutes_resource_id(self):
        fake = FakeOpener(FakeResponse())
        output = io.StringIO()
        with redirect_stdout(output):
            result = security.run_manifest(make_manifest("saas", ["multi_tenant"]), self.env(), fake)
        self.assertEqual(result, 0)
        self.assertEqual(fake.request.full_url, "https://staging.example.test/api/records/record-b-123")
        self.assertEqual(fake.request.get_header("Authorization"), "never-print-this-token")
        self.assertNotIn("never-print-this-token", output.getvalue())

    def test_fails_if_private_marker_appears_in_response(self):
        fake = FakeOpener(FakeResponse(403, b'{"error":"private-marker-b"}'))
        with redirect_stdout(io.StringIO()):
            result = security.run_manifest(make_manifest("saas", ["multi_tenant"]), self.env(), fake)
        self.assertEqual(result, 1)

    def test_fails_if_expected_denial_is_not_returned(self):
        fake = FakeOpener(FakeResponse(200, b'{"id":"record-b-123"}'))
        with redirect_stdout(io.StringIO()):
            result = security.run_manifest(make_manifest("saas", ["multi_tenant"]), self.env(), fake)
        self.assertEqual(result, 1)

    def test_redirect_is_not_followed(self):
        import urllib.error
        class RedirectOpener:
            def open(self, request, timeout=12):
                raise urllib.error.HTTPError(request.full_url, 302, "redirect", {}, io.BytesIO(b""))
        with redirect_stdout(io.StringIO()):
            result = security.run_manifest(make_manifest("saas", ["multi_tenant"]), self.env(), RedirectOpener())
        self.assertEqual(result, 1)


if __name__ == "__main__":
    unittest.main()
