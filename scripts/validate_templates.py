import json
import pathlib
import re
import sys

TEMPLATES_DIR = pathlib.Path(__file__).resolve().parent.parent / "templates"
SECRET_PATTERN = re.compile(r"apify_api_[A-Za-z0-9]{10,}|sk-[A-Za-z0-9]{20,}")

REQUIRED_TOP_KEYS = {"name", "nodes", "connections", "settings"}


def validate_template(path: pathlib.Path) -> list[str]:
    errors: list[str] = []
    raw = path.read_text(encoding="utf-8")

    if SECRET_PATTERN.search(raw):
        errors.append(f"{path.name}: Detected potential hardcoded secret token")

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        return [f"{path.name}: Invalid JSON ({exc})"]

    missing = REQUIRED_TOP_KEYS - set(data.keys())
    if missing:
        errors.append(f"{path.name}: Missing required keys: {sorted(missing)}")

    nodes = data.get("nodes") or []
    if not isinstance(nodes, list) or len(nodes) < 3:
        errors.append(f"{path.name}: Expected at least 3 nodes")
        return errors

    node_names: set[str] = set()
    node_ids: set[str] = set()
    sticky_count = 0

    for idx, node in enumerate(nodes):
        nid = node.get("id")
        nname = node.get("name")
        ntype = node.get("type")
        pos = node.get("position")
        if not nid or not nname or not ntype:
            errors.append(f"{path.name}: Node #{idx} missing id/name/type")
            continue
        if nid in node_ids:
            errors.append(f"{path.name}: Duplicate node id '{nid}'")
        if nname in node_names:
            errors.append(f"{path.name}: Duplicate node name '{nname}'")
        node_ids.add(nid)
        node_names.add(nname)

        if not (isinstance(pos, list) and len(pos) == 2 and all(isinstance(v, (int, float)) for v in pos)):
            errors.append(f"{path.name}: Node '{nname}' has invalid position {pos!r}")

        if ntype == "n8n-nodes-base.stickyNote":
            sticky_count += 1
        elif not (ntype.startswith("n8n-nodes-base.") or ntype.startswith("@n8n/n8n-nodes-langchain.")):
            errors.append(f"{path.name}: Non-built-in community node disallowed for n8n Cloud templates: '{ntype}'")

        if ntype == "@n8n/n8n-nodes-langchain.mcpClientTool":
            params = node.get("parameters") or {}
            if params.get("serverTransport") != "httpStreamable":
                errors.append(f"{path.name}: MCP node '{nname}' must use serverTransport='httpStreamable'")
            if not str(params.get("endpointUrl", "")).startswith("https://lightbreak--"):
                errors.append(f"{path.name}: MCP node '{nname}' missing valid https://lightbreak-- endpointUrl")

    if sticky_count < 1:
        errors.append(f"{path.name}: Requires at least 1 Sticky Note for creators.n8n.io review")

    connections = data.get("connections") or {}
    for src_name, port_map in connections.items():
        if src_name not in node_names:
            errors.append(f"{path.name}: Connection source '{src_name}' does not match any node")
            continue
        for _port_type, branches in port_map.items():
            for branch in branches:
                for edge in branch:
                    target = edge.get("node")
                    if target not in node_names:
                        errors.append(f"{path.name}: Connection target '{target}' from '{src_name}' not found")

    return errors


def main() -> int:
    files = sorted(TEMPLATES_DIR.glob("*.json"))
    if not files:
        print("ERROR: No template JSON files found.", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    for f in files:
        errs = validate_template(f)
        if errs:
            all_errors.extend(errs)
        else:
            data = json.loads(f.read_text(encoding="utf-8"))
            print(f"[PASS] {f.name} ({len(data['nodes'])} nodes, {len(data['connections'])} wired sources)")

    if all_errors:
        for e in all_errors:
            print(f"[FAIL] {e}", file=sys.stderr)
        return 1

    print(f"All {len(files)}/{len(files)} n8n Cloud workflow templates validated cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
