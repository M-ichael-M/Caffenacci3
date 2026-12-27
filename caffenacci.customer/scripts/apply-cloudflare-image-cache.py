"""Deploy the public image cache rule using the Cloudflare Rulesets API."""

import argparse
import json
import os
from pathlib import Path
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


RULE_PATH = Path(__file__).with_name("cloudflare-image-cache-rule.json")
API = "https://api.cloudflare.com/client/v4"
PHASE = "http_request_cache_settings"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Write the rule to Cloudflare")
    args = parser.parse_args()
    rule = json.loads(RULE_PATH.read_text(encoding="utf-8"))
    if not args.apply:
        print(json.dumps(rule, indent=2, ensure_ascii=False))
        return

    zone = os.environ.get("CLOUDFLARE_ZONE_ID", "")
    token = os.environ.get("CLOUDFLARE_API_TOKEN", "")
    if not zone or not token or not all(c in "0123456789abcdefABCDEF" for c in zone) or len(zone) != 32:
        sys.exit("Set CLOUDFLARE_ZONE_ID (32 hex characters) and CLOUDFLARE_API_TOKEN.")

    def request(method, path, body=None, allow_missing=False):
        data = json.dumps(body).encode("utf-8") if body is not None else None
        req = Request(
            API + path, data=data, method=method,
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        )
        try:
            with urlopen(req, timeout=30) as response:
                result = json.load(response)
        except HTTPError as exc:
            if allow_missing and exc.code == 404:
                return None
            raise RuntimeError(f"Cloudflare returned HTTP {exc.code}") from exc
        except URLError as exc:
            raise RuntimeError(f"Cloudflare connection failed: {exc.reason}") from exc
        if not result.get("success"):
            raise RuntimeError(f"Cloudflare API error: {result.get('errors')}")
        return result["result"]

    base = f"/zones/{zone}/rulesets"
    ruleset = request("GET", f"{base}/phases/{PHASE}/entrypoint", allow_missing=True)
    if ruleset is None:
        request("POST", base, {
            "name": "Public image cache", "kind": "zone", "phase": PHASE, "rules": [rule],
        })
        print("Created cache ruleset and image rule.")
        return

    existing = [item for item in ruleset.get("rules", []) if item.get("ref") == rule["ref"]]
    if len(existing) > 1:
        sys.exit("Multiple rules have the managed reference; no changes made.")
    if existing:
        if all(existing[0].get(key) == value for key, value in rule.items()):
            print("Cache rule already up to date.")
            return
        request("PATCH", f"{base}/{ruleset['id']}/rules/{existing[0]['id']}", rule)
        print("Updated cache rule.")
    else:
        request("POST", f"{base}/{ruleset['id']}/rules", rule)
        print("Added cache rule.")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, ValueError, OSError) as exc:
        sys.exit(str(exc))
