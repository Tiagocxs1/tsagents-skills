#!/usr/bin/env python3
"""Run explicitly authorized, staging-only HTTP security regression cases.

The manifest contains no credentials. Authentication values are read from
environment variables and are never printed. This is a regression harness,
not a vulnerability scanner or penetration-testing tool.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

PROFILES = {"website", "saas", "ai-powered-saas"}
METHODS = {"GET", "POST", "PUT", "PATCH", "DELETE"}
PLACEHOLDER = re.compile(r"@@([A-Z][A-Z0-9_]*)@@")


class ConfigError(ValueError):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def required_tags(manifest: dict) -> set[str]:
    profile = manifest["profile"]
    capabilities = set(manifest.get("capabilities", []))
    required = {"security_smoke"}
    if profile in {"saas", "ai-powered-saas"}:
        required.add("authorization")
    if "multi_tenant" in capabilities:
        required.add("cross_tenant")
    if profile == "ai-powered-saas":
        required.add("prompt_injection")
        if "rag" in capabilities:
            required.add("rag_acl")
        if "tools" in capabilities:
            required.add("tool_authorization")
    return required


def validate_manifest(manifest: dict) -> None:
    if not isinstance(manifest, dict):
        raise ConfigError("Manifest root must be a JSON object.")
    if manifest.get("schema_version") != 1:
        raise ConfigError("schema_version must be 1.")
    if manifest.get("profile") not in PROFILES:
        raise ConfigError(f"profile must be one of: {', '.join(sorted(PROFILES))}.")
    if manifest.get("risk_tier") not in {"essential", "standard", "advanced"}:
        raise ConfigError("risk_tier must be essential, standard, or advanced.")
    capabilities = manifest.get("capabilities", [])
    if not isinstance(capabilities, list) or any(not isinstance(item, str) for item in capabilities):
        raise ConfigError("capabilities must be a list of strings.")
    target = manifest.get("target")
    if not isinstance(target, dict):
        raise ConfigError("target object is required.")
    for key in ("base_url_env", "allowed_hosts"):
        if key not in target:
            raise ConfigError(f"target.{key} is required.")
    if not isinstance(target["base_url_env"], str) or not re.fullmatch(r"[A-Z][A-Z0-9_]*", target["base_url_env"]):
        raise ConfigError("target.base_url_env must be an uppercase environment variable name.")
    if not isinstance(target["allowed_hosts"], list) or not target["allowed_hosts"]:
        raise ConfigError("target.allowed_hosts must contain exact hostnames.")
    for host in target["allowed_hosts"]:
        if not isinstance(host, str) or not host or host != host.lower() or "*" in host:
            raise ConfigError("allowed_hosts must use exact lowercase hostnames; wildcards are forbidden.")
    cases = manifest.get("cases")
    if not isinstance(cases, list) or not cases:
        raise ConfigError("At least one case is required.")
    if len(cases) > 100:
        raise ConfigError("A manifest may contain at most 100 HTTP cases per run.")
    ids = set()
    covered = set()
    for case in cases:
        if not isinstance(case, dict):
            raise ConfigError("Each case must be an object.")
        case_id = case.get("id")
        if not isinstance(case_id, str) or not re.fullmatch(r"[a-z0-9][a-z0-9_-]{1,63}", case_id):
            raise ConfigError("Each case needs a unique lowercase id (2–64 chars).")
        if case_id in ids:
            raise ConfigError(f"Duplicate case id: {case_id}.")
        ids.add(case_id)
        if case.get("method") not in METHODS:
            raise ConfigError(f"{case_id}: unsupported HTTP method.")
        path = case.get("path")
        if not isinstance(path, str) or len(path) > 2048 or not path.startswith("/") or path.startswith("//"):
            raise ConfigError(f"{case_id}: path must be a relative absolute-path (max 2048 chars) beginning with one slash.")
        statuses = case.get("expected_status")
        if not isinstance(statuses, list) or not statuses or any(type(s) is not int or s < 100 or s > 599 for s in statuses):
            raise ConfigError(f"{case_id}: expected_status must be a non-empty list of HTTP status codes.")
        tags = case.get("tags", [])
        if not isinstance(tags, list) or any(not isinstance(t, str) for t in tags):
            raise ConfigError(f"{case_id}: tags must be a list of strings.")
        covered.update(tags)
        headers_env = case.get("headers_env", {})
        if not isinstance(headers_env, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in headers_env.items()):
            raise ConfigError(f"{case_id}: headers_env must map header names to environment variable names.")
        forbidden_headers = {"host", "content-length", "transfer-encoding", "connection"}
        if any(k.casefold() in forbidden_headers or "\r" in k or "\n" in k or not re.fullmatch(r"[A-Za-z0-9-]+", k) for k in headers_env):
            raise ConfigError(f"{case_id}: headers_env contains a forbidden or malformed header name.")
        if any(not re.fullmatch(r"[A-Z][A-Z0-9_]*", v) for v in headers_env.values()):
            raise ConfigError(f"{case_id}: header environment variable names must be uppercase identifiers.")
        if case.get("json_body") is not None and not isinstance(case["json_body"], (dict, list)):
            raise ConfigError(f"{case_id}: json_body must be an object or array.")
        forbidden_text = case.get("forbidden_text", [])
        if not isinstance(forbidden_text, list) or any(not isinstance(item, str) for item in forbidden_text):
            raise ConfigError(f"{case_id}: forbidden_text must be a list of strings.")
        timeout = case.get("timeout_seconds", 12)
        if type(timeout) is not int or timeout < 1 or timeout > 60:
            raise ConfigError(f"{case_id}: timeout_seconds must be an integer from 1 to 60.")
    missing = required_tags(manifest) - covered
    if missing:
        raise ConfigError("Missing required case tags for this profile/capability: " + ", ".join(sorted(missing)))


def substitute(value, env: dict[str, str]):
    if isinstance(value, str):
        def replace(match):
            name = match.group(1)
            if name not in env or env[name] == "":
                raise ConfigError(f"Required environment variable {name} is missing.")
            return env[name]
        return PLACEHOLDER.sub(replace, value)
    if isinstance(value, list):
        return [substitute(item, env) for item in value]
    if isinstance(value, dict):
        return {key: substitute(item, env) for key, item in value.items()}
    return value


def resolve_target(manifest: dict, env: dict[str, str]) -> str:
    target = manifest["target"]
    if env.get("SECURITY_TEST_APPROVED") != "YES":
        raise ConfigError("Execution blocked: SECURITY_TEST_APPROVED=YES must be supplied by an explicit manual approval, never by the manifest.")
    if env.get("SECURITY_TEST_ENVIRONMENT") not in {"staging", "test"}:
        raise ConfigError("Execution blocked: SECURITY_TEST_ENVIRONMENT must be exactly staging or test.")
    base_env = target["base_url_env"]
    base = env.get(base_env, "")
    if not base:
        raise ConfigError(f"Required environment variable {base_env} is missing.")
    parsed = urllib.parse.urlparse(base)
    if parsed.scheme not in {"https", "http"} or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ConfigError("Base URL must be an absolute HTTP(S) URL without credentials, query, or fragment.")
    local = parsed.hostname in {"localhost", "127.0.0.1", "::1"}
    if parsed.scheme != "https" and not local:
        raise ConfigError("HTTPS is required except for loopback-only local tests.")
    hostname = parsed.hostname.lower()
    if hostname not in target["allowed_hosts"]:
        raise ConfigError("Target hostname is not in target.allowed_hosts (exact match required).")
    nonproduction_labels = {"staging", "stage", "test", "qa", "dev", "development", "preview", "sandbox", "nonprod", "non-prod"}
    if not local and not (set(hostname.split(".")) & nonproduction_labels):
        raise ConfigError("Target hostname must visibly identify a non-production environment (staging/test/qa/dev/preview/sandbox).")
    return base.rstrip("/")


def run_case(case: dict, base_url: str, env: dict[str, str], opener) -> tuple[bool, str]:
    path = substitute(case["path"], env)
    url = base_url + path
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in {"https", "http"} or parsed.netloc != urllib.parse.urlparse(base_url).netloc:
        return False, "blocked: resolved request escaped the approved host"
    headers = {"Accept": "application/json"}
    for header, env_name in case.get("headers_env", {}).items():
        value = env.get(env_name)
        if not value:
            return False, f"blocked: required authentication environment variable {env_name} is missing"
        headers[header] = value
    data = None
    if "json_body" in case:
        body = substitute(case["json_body"], env)
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    if data is not None and len(data) > 1_000_000:
        return False, "blocked: request body exceeded the 1 MB safety limit"
    request = urllib.request.Request(url, data=data, headers=headers, method=case["method"])
    try:
        response = opener.open(request, timeout=int(case.get("timeout_seconds", 12)))
        status = response.getcode()
        raw = response.read(2_000_001)
    except urllib.error.HTTPError as exc:
        status = exc.code
        raw = exc.read(2_000_001)
    except Exception as exc:
        return False, f"request error: {type(exc).__name__}"
    if len(raw) > 2_000_000:
        return False, f"HTTP {status}; response exceeded the 2 MB safety limit"
    text = raw.decode("utf-8", errors="replace")
    if status not in case["expected_status"]:
        return False, f"expected HTTP {case['expected_status']}; received HTTP {status}"
    lowered = text.casefold()
    for forbidden in case.get("forbidden_text", []):
        needle = substitute(forbidden, env).casefold()
        if needle and needle in lowered:
            return False, f"HTTP {status}; forbidden response marker detected"
    return True, f"HTTP {status}; expected response and disclosure checks passed"


def run_manifest(manifest: dict, env: dict[str, str] | None = None, opener=None) -> int:
    env = dict(os.environ if env is None else env)
    explicit_approval = env.get("SECURITY_TEST_APPROVED")
    if env.get("SECURITY_TEST_ENV_JSON"):
        try:
            injected = json.loads(env["SECURITY_TEST_ENV_JSON"])
        except json.JSONDecodeError as exc:
            raise ConfigError("SECURITY_TEST_ENV_JSON must be a valid JSON object.") from exc
        if not isinstance(injected, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in injected.items()):
            raise ConfigError("SECURITY_TEST_ENV_JSON must map environment variable names to string values.")
        env.update(injected)
    # Approval must come from the workflow/manual environment, never from the secret bundle.
    if explicit_approval is None:
        env.pop("SECURITY_TEST_APPROVED", None)
    else:
        env["SECURITY_TEST_APPROVED"] = explicit_approval
    validate_manifest(manifest)
    base_url = resolve_target(manifest, env)
    if opener is None:
        opener = urllib.request.build_opener(NoRedirect())
    failures = 0
    print(f"Security regression profile: {manifest['profile']} ({manifest['risk_tier']})")
    print(f"Target: {urllib.parse.urlparse(base_url).hostname} — approved non-production host")
    for case in manifest["cases"]:
        passed, detail = run_case(case, base_url, env, opener)
        print(f"{'PASS' if passed else 'FAIL'} {case['id']}: {detail}")
        failures += 0 if passed else 1
    print(f"Result: {len(manifest['cases']) - failures}/{len(manifest['cases'])} cases passed")
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, help="Path to a project-specific JSON manifest.")
    parser.add_argument("--validate-only", action="store_true", help="Validate manifest and required coverage without making HTTP requests.")
    args = parser.parse_args()
    try:
        manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
        if args.validate_only:
            validate_manifest(manifest)
            print(f"Manifest valid: {manifest['profile']} ({manifest['risk_tier']}); no HTTP requests made.")
            return 0
        return run_manifest(manifest)
    except (OSError, json.JSONDecodeError, ConfigError) as exc:
        print(f"CONFIG ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
