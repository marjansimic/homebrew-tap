"""Sync the tap to the latest stable GitHub release without executing release code."""
import base64
import json
import re
import sys
from pathlib import Path
from urllib.request import urlopen


def api(path):
    with urlopen(f"https://api.github.com/repos/marjansimic/psps/{path}", timeout=30) as response:
        return json.load(response)


def update(formula, version, revision):
    current = re.findall(r'^  version "([0-9]+\.[0-9]+\.[0-9]+)"$', formula, re.M)
    pins = re.findall(r'^      revision: "([a-f0-9]{40})"$', formula, re.M)
    if len(current) != 1 or len(pins) != 1:
        sys.exit("Unexpected psps formula format")
    if tuple(map(int, version.split("."))) < tuple(map(int, current[0].split("."))):
        sys.exit("Refusing to downgrade psps")
    return formula.replace(f'version "{current[0]}"', f'version "{version}"').replace(
        f'revision: "{pins[0]}"', f'revision: "{revision}"'
    )


def main():
    tag = api("releases/latest")["tag_name"]
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
        sys.exit(f"Unexpected stable tag: {tag}")
    version = tag[1:]
    revision = api(f"commits/{tag}")["sha"]

    def source(name):
        data = api(f"contents/{name}?ref={revision}")
        return base64.b64decode(data["content"]).decode()

    if json.loads(source("package.json"))["version"] != version:
        sys.exit("package.json version differs from release tag")
    if f"const VERSION = '{version}'" not in source("psps.js").splitlines():
        sys.exit("CLI version differs from release tag")
    path = Path("Formula/psps.rb")
    original = path.read_text()
    updated = update(original, version, revision)
    if updated != original:
        path.write_text(updated)
    print(f"psps {version} ({revision})")


if __name__ == "__main__":
    main()
