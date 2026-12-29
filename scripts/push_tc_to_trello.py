#!/usr/bin/env python3
"""Push Markdown QA Test Cases (*_TC.md) to a Trello board via Trello REST API.

Features:
- Pure Python 3 standard library (zero external dependencies)
- Parses all *_TC.md files or specific files passed via CLI
- Maps test cases to Trello lists by Status (Not Executed / Evidence Attached / Pass / Fail)
- Auto-creates missing lists and labels (Module, Priority, Type) on the target board
- Idempotent sync: updates existing cards by [TC-ID] prefix and moves lists when status changes
- Uploads local evidence files directly to Trello cards (with automatic GitHub URL fallback
  for files exceeding Trello's 10 MB free-tier upload limit)
"""

from __future__ import annotations

import argparse
import getpass
import hashlib
import json
import mimetypes
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

TRELLO_API_BASE = "https://api.trello.com/1"
MAX_TRELLO_DESC_LEN = 16000
DEFAULT_STATUS_ORDER = ["Not Executed", "Evidence Attached", "In Progress", "Partial", "Pass", "Fail", "Blocked"]

PRIORITY_COLORS = {
    "Critical": "red",
    "High": "orange",
    "Medium": "yellow",
    "Low": "green",
}

TYPE_COLORS = {
    "Positive": "lime",
    "Negative": "pink",
    "Boundary": "black",
    "Edge Case": "",
}

MODULE_COLORS = {
    "Premium": "purple",
    "Exercise": "blue",
    "Onboarding": "sky",
    "Homepage": "green",
    "Insight": "orange",
    "Lainnya": "yellow",
}


@dataclass
class EvidenceItem:
    label: str
    rel_path: str
    abs_path: Path


@dataclass
class TestCase:
    tc_id: str
    title: str
    source_file: str
    module_group: str
    module_feature: str = ""
    tc_type: str = ""
    priority: str = ""
    prd_ref: str = ""
    preconditions: str = ""
    test_data: str = ""
    test_steps: str = ""
    expected_result: str = ""
    actual_result: str = ""
    status: str = "Not Executed"
    evidences: list[EvidenceItem] = field(default_factory=list)
    feature: str = ""
    account_type: str = ""
    test_scenario: str = ""
    notes: str = ""
    risk_info: str = ""
    acceptance_criteria: str = ""
    env_tools: str = ""


def configure_console_encoding() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def load_dotenv(env_path: Path, override: bool = False) -> None:
    if not env_path.is_file():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
            value = value[1:-1]
        if key and (override or key not in os.environ):
            os.environ[key] = value


def is_placeholder_value(val: str) -> bool:
    lower = val.strip().lower()
    return not lower or (lower.startswith("your_") and lower.endswith("_here"))


def get_trello_config(env_path: Path, reload_env: bool = False) -> tuple[str, str, str]:
    if reload_env:
        load_dotenv(env_path, override=True)
    api_key = os.environ.get("TRELLO_API_KEY", "").strip()
    token = os.environ.get("TRELLO_TOKEN", "").strip()
    board_id = os.environ.get("TRELLO_BOARD_ID", "").strip()
    return (
        "" if is_placeholder_value(api_key) else api_key,
        "" if is_placeholder_value(token) else token,
        "" if is_placeholder_value(board_id) else board_id,
    )


def detect_github_repo_base(repo_root: Path) -> str:
    """Return https://github.com/<owner>/<repo>/blob/<branch> if detectable."""
    env_url = os.environ.get("GITHUB_REPO_URL", "").strip().rstrip("/")
    branch = os.environ.get("GITHUB_BRANCH", "").strip()
    if env_url:
        branch = branch or "main"
        return f"{env_url}/blob/{branch}"

    try:
        remote = subprocess.check_output(
            ["git", "config", "--get", "remote.origin.url"],
            cwd=repo_root,
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
    except Exception:
        return ""

    if not branch:
        try:
            branch = subprocess.check_output(
                ["git", "branch", "--show-current"],
                cwd=repo_root,
                stderr=subprocess.DEVNULL,
                text=True,
            ).strip() or "main"
        except Exception:
            branch = "main"

    https_match = re.match(r"https?://github\.com/([^/]+/[^/]+?)(?:\.git)?$", remote)
    ssh_match = re.match(r"git@github\.com:([^/]+/[^/]+?)(?:\.git)?$", remote)
    slug = (https_match or ssh_match).group(1) if (https_match or ssh_match) else ""
    if not slug:
        return ""
    return f"https://github.com/{slug}/blob/{branch}"


def clean_inline_code(text: str) -> str:
    cleaned = re.sub(r"^[\s*_`]+|[\s*_`]+$", "", text).strip()
    return cleaned


def normalize_status(status_raw: str) -> str:
    # Strip trailing parenthetical notes like "*(Pending Video Triage)*"
    first_line = status_raw.splitlines()[0] if status_raw else ""
    first_line = re.sub(r"\*?\([^)]*\)\*?", "", first_line).strip()
    cleaned = clean_inline_code(first_line).strip()
    upper = cleaned.upper()
    if upper == "PASS":
        return "Pass"
    if upper == "FAIL":
        return "Fail"
    if upper == "PARTIAL":
        return "Partial"
    if upper in ("NOT RUN", "NOT EXECUTED"):
        return "Not Executed"
    if upper == "IN PROGRESS":
        return "In Progress"
    if upper == "BLOCKED":
        return "Blocked"
    if upper.startswith("EVIDENCE ATTACHED"):
        return "Evidence Attached"
    if not cleaned:
        return "Not Executed"
    return cleaned.title()


def clean_md_cell(text: str, github_base: str = "") -> str:
    cleaned = text.replace(r"\|", "|")
    cleaned = re.sub(r"<br\s*/?>", "\n", cleaned, flags=re.IGNORECASE)
    if github_base:
        def _resolve_link(match: re.Match[str]) -> str:
            label, target = match.group(1), match.group(2)
            if target.startswith("./"):
                rel = target[2:]
                return f"[{label}]({github_base}/{rel})"
            return match.group(0)

        cleaned = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _resolve_link, cleaned)
    return cleaned.strip()


DEFAULT_TC_FILE = "TEST_CASE_OYEN_TEMBUS_PTN.md"

TC_PREFIX_MODULES = {
    "TC-LOG": "Onboarding",
    "TC-SGN": "Onboarding",
    "TC-ONB": "Onboarding",
    "TC-EXC": "Exercise",
    "TC-PRM": "Premium",
}


def infer_module_group(tc_id: str, md_path: Path) -> str:
    upper_id = tc_id.upper()
    for prefix, module_name in TC_PREFIX_MODULES.items():
        if upper_id.startswith(prefix + "-") or upper_id == prefix:
            return module_name
    m_num = re.match(r"^TC-(\d+)$", upper_id)
    if m_num:
        num = int(m_num.group(1))
        if num <= 52 or num in (151, 152):
            return "Homepage"
        if num <= 122 or num == 153:
            return "Insight"
        return "Lainnya"
    parts = md_path.parts
    if "test-cases" in parts:
        idx = parts.index("test-cases")
        if idx + 1 < len(parts) and parts[idx + 1] not in ("Shared", "Free", "Premium"):
            return parts[idx + 1]
    stem = md_path.stem
    if stem.endswith("_TC"):
        stem = stem[:-3]
    return stem.replace("_", " ").title()


FIELD_NAME_MAP = {
    "tc id": "tc_id",
    "test case id": "tc_id",
    "module": "module_group",
    "modul": "module_group",
    "modul / fitur": "module_feature",
    "feature": "feature",
    "fitur": "feature",
    "account type": "account_type",
    "tipe akun": "account_type",
    "test scenario": "test_scenario",
    "skenario pengujian": "test_scenario",
    "skenario": "test_scenario",
    "test type": "tc_type",
    "tipe": "tc_type",
    "tipe / prioritas": "type_and_priority",
    "priority": "priority",
    "prioritas": "priority",
    "preconditions": "preconditions",
    "prasyarat": "preconditions",
    "test data": "test_data",
    "data uji": "test_data",
    "test steps": "test_steps",
    "langkah-langkah pengujian": "test_steps",
    "langkah pengujian": "test_steps",
    "langkah": "test_steps",
    "expected result": "expected_result",
    "hasil yang diharapkan": "expected_result",
    "actual result": "actual_result",
    "hasil aktual": "actual_result",
    "status": "status",
    "evidence": "evidence",
    "bukti": "evidence",
    "notes": "notes",
    "catatan": "notes",
    "referensi prd": "prd_ref",
    "prd ref": "prd_ref",
    "risk id / level": "risk_info",
    "acceptance criteria (given/when/then)": "acceptance_criteria",
    "environment & testability tools": "env_tools",
}


def parse_tc_markdown(md_path: Path, repo_root: Path) -> list[TestCase]:
    try:
        source_file = md_path.relative_to(repo_root).as_posix()
    except ValueError:
        source_file = md_path.name

    content = md_path.read_text(encoding="utf-8")
    lines = content.splitlines()

    test_cases: list[TestCase] = []
    current_tc: TestCase | None = None
    current_field: str | None = None
    field_buffer: list[str] = []

    heading_re = re.compile(r"^#{2,3}\s+(TC-[A-Z0-9-]+)\s+[—–-]\s+(.+?)\s*$", re.IGNORECASE)
    table_row_re = re.compile(r"^\|\s*\*\*([^*]+)\*\*\s*\|\s*(.*?)\s*\|$")
    kv_re = re.compile(r"^\s*(?:\#+\s*|\*\*|\*)*\s*([A-Za-z0-9\s\/-]+?)\s*(?:\*\*|\*)*:\s*(.*)$")

    def flush_field():
        nonlocal current_tc, current_field, field_buffer
        if current_tc is None or current_field is None:
            field_buffer.clear()
            return

        raw_val = "\n".join(field_buffer).strip()
        field_buffer.clear()

        if current_field == "tc_id":
            parsed_id = clean_inline_code(raw_val)
            if parsed_id:
                current_tc.tc_id = parsed_id
                if not current_tc.module_group:
                    current_tc.module_group = infer_module_group(parsed_id, md_path)
        elif current_field == "module_group":
            val = clean_inline_code(raw_val)
            if val:
                current_tc.module_group = val
        elif current_field == "module_feature":
            current_tc.module_feature = raw_val
        elif current_field == "feature":
            current_tc.feature = clean_inline_code(raw_val)
        elif current_field == "account_type":
            current_tc.account_type = clean_inline_code(raw_val)
        elif current_field == "test_scenario":
            current_tc.test_scenario = raw_val
        elif current_field == "tc_type":
            current_tc.tc_type = clean_inline_code(raw_val)
        elif current_field == "type_and_priority":
            parts = re.split(r"\\?\|", raw_val)
            if len(parts) >= 1:
                current_tc.tc_type = clean_inline_code(parts[0])
            if len(parts) >= 2:
                current_tc.priority = clean_inline_code(parts[1])
        elif current_field == "priority":
            current_tc.priority = clean_inline_code(raw_val)
        elif current_field == "prd_ref":
            current_tc.prd_ref = raw_val
        elif current_field == "preconditions":
            current_tc.preconditions = raw_val
        elif current_field == "test_data":
            current_tc.test_data = raw_val
        elif current_field == "test_steps":
            current_tc.test_steps = raw_val
        elif current_field == "expected_result":
            current_tc.expected_result = raw_val
        elif current_field == "actual_result":
            current_tc.actual_result = raw_val
        elif current_field == "status":
            current_tc.status = normalize_status(raw_val)
        elif current_field == "evidence":
            for label, target in re.findall(r"\[([^\]]+)\]\(((?:[^\s()]+|\([^()]*\))+)\)", raw_val):
                target_str = target.strip()
                if target_str.startswith("http://") or target_str.startswith("https://"):
                    abs_path = Path(target_str)
                    rel_path = target_str
                else:
                    unquoted = urllib.parse.unquote(target_str)
                    abs_path = (md_path.parent / unquoted).resolve()
                    try:
                        rel_path = abs_path.relative_to(repo_root).as_posix()
                    except ValueError:
                        rel_path = unquoted.lstrip("./")
                if not any(e.label == label.strip() and e.rel_path == rel_path for e in current_tc.evidences):
                    current_tc.evidences.append(
                        EvidenceItem(label=label.strip(), rel_path=rel_path, abs_path=abs_path)
                    )
        elif current_field == "notes":
            current_tc.notes = raw_val
        elif current_field == "risk_info":
            current_tc.risk_info = raw_val
        elif current_field == "acceptance_criteria":
            current_tc.acceptance_criteria = raw_val
        elif current_field == "env_tools":
            current_tc.env_tools = raw_val

        current_field = None

    def finalize_tc():
        nonlocal current_tc
        if current_tc is None:
            return

        flush_field()

        if not current_tc.tc_id:
            m_fn = re.search(r"(TC-[A-Z0-9-]+)", md_path.stem, re.IGNORECASE)
            if m_fn:
                current_tc.tc_id = m_fn.group(1).upper()

        if not current_tc.tc_id:
            current_tc = None
            return

        if not current_tc.title:
            if current_tc.feature:
                current_tc.title = current_tc.feature
            elif current_tc.test_scenario:
                current_tc.title = current_tc.test_scenario
            else:
                current_tc.title = current_tc.tc_id

        current_tc.status = normalize_status(current_tc.status)
        test_cases.append(current_tc)
        current_tc = None

    for line in lines:
        stripped = line.strip()

        heading_match = heading_re.match(stripped)
        if heading_match:
            finalize_tc()
            tc_id = heading_match.group(1).strip()
            title = heading_match.group(2).strip()
            current_tc = TestCase(
                tc_id=tc_id,
                title=title,
                source_file=source_file,
                module_group=infer_module_group(tc_id, md_path),
            )
            continue

        if stripped.startswith("## ") and not heading_match:
            clean_sec = stripped.lstrip("#").strip().rstrip(":")
            sec_key = FIELD_NAME_MAP.get(clean_sec.lower())
            if sec_key:
                if current_tc is None:
                    current_tc = TestCase(
                        tc_id="",
                        title="",
                        source_file=source_file,
                        module_group=infer_module_group("", md_path),
                    )
                flush_field()
                current_field = sec_key
                continue
            else:
                if current_tc is not None and len(test_cases) > 0:
                    finalize_tc()
                    continue

        if current_tc is None:
            current_tc = TestCase(
                tc_id="",
                title="",
                source_file=source_file,
                module_group=infer_module_group("", md_path),
            )

        if stripped == "---":
            flush_field()
            continue

        table_match = table_row_re.match(stripped)
        if table_match:
            raw_field = table_match.group(1).strip().lower()
            val = table_match.group(2).strip()
            field_key = FIELD_NAME_MAP.get(raw_field)
            flush_field()
            if field_key:
                current_field = field_key
                field_buffer.append(val)
            continue

        kv_match = kv_re.match(stripped)
        if kv_match:
            raw_field = kv_match.group(1).strip().lower()
            field_key = FIELD_NAME_MAP.get(raw_field)
            if field_key:
                flush_field()
                current_field = field_key
                val = kv_match.group(2).strip()
                if val:
                    field_buffer.append(val)
                continue

        if current_field:
            field_buffer.append(line)

    finalize_tc()
    return test_cases


def format_card_name(tc: TestCase) -> str:
    plain_title = re.sub(r"[`*_]", "", tc.title).strip()
    if plain_title and plain_title != tc.tc_id:
        return f"[{tc.tc_id}] {plain_title}"
    return f"[{tc.tc_id}]"


def format_card_description(tc: TestCase, github_base: str) -> str:
    source_link = (
        f"[{tc.source_file}]({github_base}/{tc.source_file})"
        if github_base
        else tc.source_file
    )

    module_val = tc.module_group or tc.module_feature or "-"
    feature_val = tc.feature or tc.module_feature or "-"

    sections = [
        f"**Test Case ID:** `{tc.tc_id}`",
        f"**Module:** {clean_md_cell(module_val, github_base)}",
        f"**Feature:** {clean_md_cell(feature_val, github_base)}",
        f"**Account Type:** {clean_md_cell(tc.account_type, github_base) or '-'}",
        f"**Test Scenario:** {clean_md_cell(tc.test_scenario, github_base) or '-'}",
        f"**Test Type:** `{tc.tc_type or '-'}`",
        f"**Priority:** `{tc.priority or '-'}`",
        f"**Status:** `{tc.status}`",
    ]
    if tc.prd_ref:
        sections.append(f"**Referensi PRD:** {clean_md_cell(tc.prd_ref, github_base)}")
    if tc.risk_info:
        sections.append(f"**Risk ID / Level:** {clean_md_cell(tc.risk_info, github_base)}")
    if tc.env_tools:
        sections.append(f"**Environment & Tools:** {clean_md_cell(tc.env_tools, github_base)}")

    sections.extend([
        f"**Sumber Dokumen:** {source_link}",
        "",
        "### Preconditions",
        clean_md_cell(tc.preconditions, github_base) or "-",
        "",
        "### Test Data",
        clean_md_cell(tc.test_data, github_base) or "-",
        "",
        "### Test Steps",
        clean_md_cell(tc.test_steps, github_base) or "-",
        "",
        "### Expected Result",
        clean_md_cell(tc.expected_result, github_base) or "-",
        "",
        "### Actual Result",
        clean_md_cell(tc.actual_result, github_base) or "-",
    ])

    if tc.acceptance_criteria:
        sections.extend([
            "",
            "### Acceptance Criteria (Given/When/Then)",
            clean_md_cell(tc.acceptance_criteria, github_base),
        ])

    if tc.evidences:
        sections.append("")
        sections.append("### Evidence")
        for ev in tc.evidences:
            if ev.rel_path.startswith("http://") or ev.rel_path.startswith("https://"):
                sections.append(f"- [{ev.label}]({ev.rel_path})")
            elif github_base:
                encoded_rel = urllib.parse.quote(ev.rel_path, safe="/")
                sections.append(f"- [{ev.label}]({github_base}/{encoded_rel})")
            else:
                sections.append(f"- `{ev.rel_path}`")

    if tc.notes:
        sections.append("")
        sections.append("### Notes")
        sections.append(clean_md_cell(tc.notes, github_base) or "-")

    desc = "\n".join(sections)
    if len(desc) > MAX_TRELLO_DESC_LEN:
        desc = desc[: MAX_TRELLO_DESC_LEN - 20] + "\n\n...(truncated)"
    return desc


class TrelloClient:
    def __init__(self, api_key: str, token: str, delay_sec: float = 0.15) -> None:
        self.api_key = api_key
        self.token = token
        self.delay_sec = delay_sec

    def _build_url(self, path: str, query: dict[str, str] | None = None) -> str:
        params = {"key": self.api_key, "token": self.token}
        if query:
            params.update(query)
        return f"{TRELLO_API_BASE}{path}?{urllib.parse.urlencode(params)}"

    def request_json(
        self,
        method: str,
        path: str,
        query: dict[str, str] | None = None,
        form_data: dict[str, str] | None = None,
        raw_body: bytes | None = None,
        content_type: str | None = None,
        max_retries: int = 3,
    ) -> Any:
        url = self._build_url(path, query)
        body = raw_body
        headers: dict[str, str] = {"Accept": "application/json"}

        if form_data is not None:
            body = urllib.parse.urlencode(form_data).encode("utf-8")
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        elif content_type:
            headers["Content-Type"] = content_type

        for attempt in range(1, max_retries + 1):
            req = urllib.request.Request(url, data=body, headers=headers, method=method)
            try:
                with urllib.request.urlopen(req, timeout=120) as resp:
                    payload = resp.read().decode("utf-8")
                    if method != "GET" and self.delay_sec > 0:
                        time.sleep(self.delay_sec)
                    return json.loads(payload) if payload else {}
            except urllib.error.HTTPError as exc:
                err_body = exc.read().decode("utf-8", errors="replace")
                if exc.code == 429 or exc.code >= 500:
                    retry_after = float(exc.headers.get("Retry-After", attempt * 2))
                    if attempt < max_retries:
                        print(
                            f"  [retry] Trello HTTP {exc.code}, waiting {retry_after:.1f}s..."
                        )
                        time.sleep(retry_after)
                        continue
                raise RuntimeError(
                    f"Trello API error {exc.code} on {method} {path}: {err_body.strip()}"
                ) from exc
            except urllib.error.URLError as exc:
                if attempt < max_retries:
                    time.sleep(attempt * 2)
                    continue
                raise RuntimeError(f"Network error calling Trello API: {exc}") from exc

        raise RuntimeError(f"Failed Trello request after {max_retries} retries: {method} {path}")

    def list_boards(self) -> list[dict[str, Any]]:
        return self.request_json(
            "GET", "/members/me/boards", query={"filter": "open", "fields": "id,name,url"}
        )

    def get_lists(self, board_id: str) -> list[dict[str, Any]]:
        return self.request_json(
            "GET", f"/boards/{board_id}/lists", query={"filter": "open", "fields": "id,name"}
        )

    def create_list(self, board_id: str, name: str) -> dict[str, Any]:
        return self.request_json(
            "POST",
            f"/boards/{board_id}/lists",
            form_data={"name": name, "pos": "bottom"},
        )

    def get_labels(self, board_id: str) -> list[dict[str, Any]]:
        return self.request_json(
            "GET",
            f"/boards/{board_id}/labels",
            query={"limit": "1000", "fields": "id,name,color"},
        )

    def create_label(self, board_id: str, name: str, color: str) -> dict[str, Any]:
        return self.request_json(
            "POST",
            f"/boards/{board_id}/labels",
            form_data={"name": name, "color": color},
        )

    def get_open_cards(self, board_id: str) -> list[dict[str, Any]]:
        return self.request_json(
            "GET",
            f"/boards/{board_id}/cards/open",
            query={"fields": "id,name,desc,idList,idLabels"},
        )

    def create_card(
        self, list_id: str, name: str, desc: str, label_ids: list[str]
    ) -> dict[str, Any]:
        return self.request_json(
            "POST",
            "/cards",
            form_data={
                "idList": list_id,
                "name": name,
                "desc": desc,
                "idLabels": ",".join(label_ids),
                "pos": "bottom",
            },
        )

    def update_card(
        self, card_id: str, list_id: str, name: str, desc: str, label_ids: list[str]
    ) -> dict[str, Any]:
        return self.request_json(
            "PUT",
            f"/cards/{card_id}",
            form_data={
                "idList": list_id,
                "name": name,
                "desc": desc,
                "idLabels": ",".join(label_ids),
            },
        )

    def get_attachments(self, card_id: str) -> list[dict[str, Any]]:
        return self.request_json(
            "GET",
            f"/cards/{card_id}/attachments",
            query={"fields": "id,name,url,fileName"},
        )

    def attach_url(self, card_id: str, name: str, url: str) -> dict[str, Any]:
        return self.request_json(
            "POST",
            f"/cards/{card_id}/attachments",
            form_data={"name": name, "url": url},
        )

    def upload_file_attachment(self, card_id: str, file_path: Path, display_name: str) -> dict[str, Any]:
        boundary = f"----TrelloBoundary{uuid.uuid4().hex}"
        mime_type = mimetypes.guess_type(file_path.name)[0] or "application/octet-stream"
        file_bytes = file_path.read_bytes()

        parts: list[bytes] = []
        for field_name, field_val in (("name", display_name), ("mimeType", mime_type)):
            parts.append(
                (
                    f"--{boundary}\r\n"
                    f'Content-Disposition: form-data; name="{field_name}"\r\n\r\n'
                    f"{field_val}\r\n"
                ).encode("utf-8")
            )

        safe_filename = file_path.name.replace('"', "")
        parts.append(
            (
                f"--{boundary}\r\n"
                f'Content-Disposition: form-data; name="file"; filename="{safe_filename}"\r\n'
                f"Content-Type: {mime_type}\r\n\r\n"
            ).encode("utf-8")
        )
        parts.append(file_bytes)
        parts.append(f"\r\n--{boundary}--\r\n".encode("utf-8"))

        body = b"".join(parts)
        return self.request_json(
            "POST",
            f"/cards/{card_id}/attachments",
            raw_body=body,
            content_type=f"multipart/form-data; boundary={boundary}",
        )


def resolve_status_list_name(status: str) -> str:
    env_map = {
        "Not Executed": os.environ.get("TRELLO_LIST_NOT_EXECUTED", "").strip(),
        "Evidence Attached": os.environ.get("TRELLO_LIST_EVIDENCE_ATTACHED", "").strip(),
        "Partial": os.environ.get("TRELLO_LIST_PARTIAL", "").strip(),
        "Pass": os.environ.get("TRELLO_LIST_PASS", "").strip(),
        "Fail": os.environ.get("TRELLO_LIST_FAIL", "").strip(),
        "In Progress": os.environ.get("TRELLO_LIST_IN_PROGRESS", "").strip(),
        "Blocked": os.environ.get("TRELLO_LIST_BLOCKED", "").strip(),
    }
    return env_map.get(status) or status


def collect_label_specs(tc: TestCase) -> list[tuple[str, str]]:
    specs: list[tuple[str, str]] = []
    mod = tc.module_group or tc.module_feature
    if mod:
        specs.append((mod, MODULE_COLORS.get(mod, "blue")))
    if tc.priority:
        specs.append((f"Priority: {tc.priority}", PRIORITY_COLORS.get(tc.priority, "yellow")))
    if tc.tc_type:
        specs.append((tc.tc_type, TYPE_COLORS.get(tc.tc_type, "")))
    return specs


def discover_tc_files(repo_root: Path, requested_files: list[str]) -> list[Path]:
    if requested_files:
        paths: list[Path] = []
        seen: set[Path] = set()
        for item in requested_files:
            candidate = Path(item)
            if not candidate.is_absolute():
                candidate = (repo_root / candidate).resolve()
            if not candidate.is_file():
                raise FileNotFoundError(f"TC file not found: {item}")
            if candidate not in seen:
                seen.add(candidate)
                paths.append(candidate)
        return paths

    tc_dir = repo_root / "test-cases"
    if tc_dir.is_dir():
        found_files: list[Path] = []
        seen_paths: set[Path] = set()
        for p in tc_dir.rglob("*.md"):
            if not p.is_file():
                continue
            if not re.match(r"^TC-\d+\.md$", p.name, re.IGNORECASE):
                continue
            parts_lower = [part.lower() for part in p.parts]
            if any(part.startswith(".") or "backup" in part or part == "node_modules" for part in parts_lower):
                continue
            resolved = p.resolve()
            if resolved not in seen_paths:
                seen_paths.add(resolved)
                found_files.append(resolved)
        if found_files:
            return sorted(
                found_files,
                key=lambda path: str(path.relative_to(repo_root).as_posix()).lower()
            )

    unified = repo_root / DEFAULT_TC_FILE
    if unified.is_file():
        return [unified]

    found = sorted(
        [p for p in repo_root.glob("*_TC.md") if p.is_file()],
        key=lambda path: str(path.relative_to(repo_root).as_posix()).lower()
    )
    if not found:
        raise FileNotFoundError(
            f"Neither test-cases/ directory, {DEFAULT_TC_FILE}, nor any *_TC.md files found in {repo_root}"
        )
    return found


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sync Markdown QA Test Cases to Trello cards mapped by Status."
    )
    parser.add_argument(
        "files",
        nargs="*",
        help=f"Specific TC Markdown file(s) to push (default: {DEFAULT_TC_FILE}).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Parse files and preview Trello lists, cards, labels, and attachments without calling Trello API.",
    )
    parser.add_argument(
        "--list-boards",
        action="store_true",
        help="List all open Trello boards accessible with your TRELLO_API_KEY and TRELLO_TOKEN.",
    )
    parser.add_argument(
        "--skip-evidence",
        action="store_true",
        help="Skip uploading/attaching evidence files to Trello cards.",
    )
    parser.add_argument(
        "--max-upload-mb",
        type=float,
        default=10.0,
        help="Max file size (MB) for direct upload before falling back to GitHub URL attachment (default: 10.0).",
    )
    parser.add_argument(
        "--status-filter",
        nargs="+",
        help='Only push test cases matching these statuses (e.g. --status-filter Pass Fail "Evidence Attached").',
    )
    parser.add_argument(
        "--module",
        nargs="+",
        help="Only push test cases matching these modules (e.g. --module Premium Exercise Onboarding).",
    )
    parser.add_argument(
        "--setup",
        action="store_true",
        help="Interactive wizard to configure TRELLO_API_KEY, TRELLO_TOKEN, and TRELLO_BOARD_ID in .env.",
    )
    parser.add_argument(
        "--watch",
        action="store_true",
        help="Watch TC Markdown file(s) and automatically run full sync to Trello whenever saved.",
    )
    parser.add_argument(
        "--interval",
        type=float,
        default=2.0,
        help="Polling interval in seconds for --watch mode (default: 2.0).",
    )
    parser.add_argument(
        "--no-initial-sync",
        action="store_true",
        help="In --watch mode, skip the initial sync on startup and only sync on subsequent saves.",
    )
    return parser.parse_args()


def print_dry_run_summary(
    test_cases: list[TestCase], github_base: str, skip_evidence: bool, max_upload_mb: float
) -> None:
    print(f"[DRY RUN] Parsed {len(test_cases)} test case(s).\n")
    by_list: dict[str, list[TestCase]] = {}
    for tc in test_cases:
        list_name = resolve_status_list_name(tc.status)
        by_list.setdefault(list_name, []).append(tc)

    print("Target Trello Lists (by Status):")
    for list_name, items in by_list.items():
        print(f"  - {list_name}: {len(items)} card(s)")

    print("\nCards Preview:")
    for tc in test_cases:
        list_name = resolve_status_list_name(tc.status)
        labels = ", ".join(name for name, _ in collect_label_specs(tc))
        print(f"  * [{list_name}] {format_card_name(tc)}  (Labels: {labels})")
        if not skip_evidence and tc.evidences:
            for ev in tc.evidences:
                if not ev.abs_path.is_file():
                    print(f"      - Evidence MISSING locally: {ev.rel_path}")
                else:
                    size_mb = ev.abs_path.stat().st_size / (1024 * 1024)
                    if size_mb <= max_upload_mb:
                        print(f"      - Upload file: {ev.rel_path} ({size_mb:.2f} MB)")
                    elif github_base:
                        print(
                            f"      - Attach GitHub URL (>{max_upload_mb:.0f} MB): "
                            f"{github_base}/{ev.rel_path} ({size_mb:.2f} MB)"
                        )
                    else:
                        print(
                            f"      - Skip upload (>{max_upload_mb:.0f} MB, no GitHub URL): "
                            f"{ev.rel_path} ({size_mb:.2f} MB)"
                        )


def sync_to_trello(
    client: TrelloClient,
    board_id: str,
    test_cases: list[TestCase],
    github_base: str,
    skip_evidence: bool,
    max_upload_mb: float,
    quiet_unchanged: bool = False,
) -> None:
    # 1. Ensure status lists exist
    existing_lists = client.get_lists(board_id)
    list_by_lower: dict[str, dict[str, Any]] = {
        lst["name"].strip().lower(): lst for lst in existing_lists
    }

    needed_statuses = list(DEFAULT_STATUS_ORDER)
    for tc in test_cases:
        if tc.status not in needed_statuses:
            needed_statuses.append(tc.status)

    status_list_ids: dict[str, str] = {}
    for status in needed_statuses:
        target_name = resolve_status_list_name(status)
        key = target_name.lower()
        if key in list_by_lower:
            status_list_ids[status] = list_by_lower[key]["id"]
        else:
            created = client.create_list(board_id, target_name)
            list_by_lower[key] = created
            status_list_ids[status] = created["id"]
            print(f"[+] Created Trello list: {target_name}")

    # 2. Ensure labels exist
    existing_labels = client.get_labels(board_id)
    label_by_lower: dict[str, dict[str, Any]] = {
        lbl["name"].strip().lower(): lbl
        for lbl in existing_labels
        if lbl.get("name")
    }

    def ensure_label(name: str, color: str) -> str:
        key = name.strip().lower()
        if key in label_by_lower:
            return label_by_lower[key]["id"]
        created = client.create_label(board_id, name, color)
        label_by_lower[key] = created
        print(f"[+] Created Trello label: {name} ({color or 'no color'})")
        return created["id"]

    # 3. Index existing open cards by [TC-ID] prefix for idempotent updates
    existing_cards = client.get_open_cards(board_id)
    card_by_tc_id: dict[str, dict[str, Any]] = {}
    tc_prefix_re = re.compile(r"^\[(TC-[A-Z0-9-]+)\]")
    for card in existing_cards:
        match = tc_prefix_re.match(card.get("name", ""))
        if match:
            card_by_tc_id[match.group(1)] = card

    created_count = 0
    updated_count = 0
    uploaded_count = 0
    url_attached_count = 0

    for tc in test_cases:
        list_id = status_list_ids.get(tc.status, status_list_ids.get("Not Executed", list(status_list_ids.values())[0]))
        card_name = format_card_name(tc)
        card_desc = format_card_description(tc, github_base)
        label_ids = [ensure_label(name, color) for name, color in collect_label_specs(tc)]

        existing = card_by_tc_id.get(tc.tc_id)
        if existing:
            card_id = existing["id"]
            needs_update = (
                existing.get("name") != card_name
                or existing.get("desc") != card_desc
                or existing.get("idList") != list_id
                or set(existing.get("idLabels", [])) != set(label_ids)
            )
            if needs_update:
                client.update_card(card_id, list_id, card_name, card_desc, label_ids)
                updated_count += 1
                print(f"[~] Updated card: {card_name} -> [{resolve_status_list_name(tc.status)}]")
            elif not quiet_unchanged:
                print(f"[=] Unchanged card: {card_name}")
        else:
            created = client.create_card(list_id, card_name, card_desc, label_ids)
            card_id = created["id"]
            card_by_tc_id[tc.tc_id] = created
            created_count += 1
            print(f"[+] Created card: {card_name} -> [{resolve_status_list_name(tc.status)}]")

        if skip_evidence or not tc.evidences:
            continue

        existing_attachments = client.get_attachments(card_id)
        existing_names = {
            (att.get("fileName") or att.get("name") or "").strip().lower()
            for att in existing_attachments
        }
        existing_urls = {
            (att.get("url") or "").strip().lower() for att in existing_attachments
        }

        for ev in tc.evidences:
            file_name_lower = ev.abs_path.name.lower()
            label_lower = ev.label.lower()
            encoded_rel = urllib.parse.quote(ev.rel_path, safe="/")
            fallback_url = f"{github_base}/{encoded_rel}" if github_base else ""

            if (
                file_name_lower in existing_names
                or label_lower in existing_names
                or (fallback_url and fallback_url.lower() in existing_urls)
            ):
                continue

            if not ev.abs_path.is_file():
                print(f"    [warn] Evidence file missing locally, skipping: {ev.rel_path}")
                continue

            size_mb = ev.abs_path.stat().st_size / (1024 * 1024)
            if size_mb <= max_upload_mb:
                try:
                    client.upload_file_attachment(card_id, ev.abs_path, ev.abs_path.name)
                    uploaded_count += 1
                    print(f"    [upload] {ev.abs_path.name} ({size_mb:.2f} MB)")
                    continue
                except RuntimeError as exc:
                    if "413" not in str(exc) or not fallback_url:
                        raise
                    print(
                        f"    [warn] Upload rejected (413) for {ev.abs_path.name}; "
                        "falling back to GitHub link."
                    )

            if fallback_url:
                client.attach_url(card_id, f"{ev.abs_path.name} (GitHub)", fallback_url)
                url_attached_count += 1
                print(
                    f"    [link] {ev.abs_path.name} ({size_mb:.2f} MB > {max_upload_mb:.0f} MB limit) "
                    "attached as GitHub URL"
                )
            else:
                print(
                    f"    [warn] Skipped {ev.abs_path.name} ({size_mb:.2f} MB > {max_upload_mb:.0f} MB limit; "
                    "set GITHUB_REPO_URL to attach as link)"
                )

    print("\nSync complete!")
    print(
        f"  Created: {created_count} | Updated: {updated_count} | "
        f"Files uploaded: {uploaded_count} | URL links attached: {url_attached_count}"
    )


def compute_files_fingerprint(paths: list[Path]) -> str:
    digest = hashlib.sha256()
    for p in paths:
        digest.update(str(p).encode("utf-8"))
        if p.is_file():
            digest.update(p.read_bytes())
    return digest.hexdigest()


def load_filtered_test_cases(
    tc_files: list[Path],
    repo_root: Path,
    module_filter: list[str] | None,
    status_filter: list[str] | None,
    verbose: bool = True,
) -> list[TestCase]:
    all_tcs: list[TestCase] = []
    tc_id_sources: dict[str, list[str]] = {}

    for md_path in tc_files:
        parsed = parse_tc_markdown(md_path, repo_root)
        if verbose:
            try:
                rel_name = md_path.relative_to(repo_root).as_posix()
            except ValueError:
                rel_name = md_path.name
            print(f"Parsed {len(parsed):2d} test case(s) from {rel_name}")
        for tc in parsed:
            all_tcs.append(tc)
            tc_id_sources.setdefault(tc.tc_id, []).append(tc.source_file)

    duplicates = {tcid: sources for tcid, sources in tc_id_sources.items() if len(sources) > 1}
    if duplicates:
        print(f"\n[WARNING] Duplicate TC ID(s) detected across files ({len(duplicates)} duplicate ID(s)):", file=sys.stderr)
        for tcid, sources in duplicates.items():
            print(f"  - {tcid}: found in {', '.join(sources)}", file=sys.stderr)
        print("", file=sys.stderr)

    if module_filter:
        allowed_modules = {m.strip().lower() for m in module_filter}
        all_tcs = [
            tc for tc in all_tcs
            if (tc.module_group and tc.module_group.lower() in allowed_modules)
            or (tc.feature and tc.feature.lower() in allowed_modules)
            or (tc.module_feature and tc.module_feature.lower() in allowed_modules)
        ]
        if verbose:
            print(f"Filtered to {len(all_tcs)} test case(s) matching module: {', '.join(module_filter)}")

    if status_filter:
        allowed = {s.strip().lower() for s in status_filter}
        all_tcs = [tc for tc in all_tcs if tc.status.lower() in allowed]
        if verbose:
            print(f"Filtered to {len(all_tcs)} test case(s) matching status: {', '.join(status_filter)}")

    return all_tcs


def run_interactive_setup(repo_root: Path) -> int:
    env_path = repo_root / ".env"
    print("=== Setup Kredensial Trello (.env) ===")
    print("1. Buka https://trello.com/power-ups/admin -> buat/buka Power-Up -> tab API key.")
    print("2. Salin API Key, lalu klik tautan 'Token' di halaman yang sama untuk membuat Token.")
    print("   (Input disimpan lokal di .env dan otomatis diabaikan oleh .gitignore)\n")

    cur_key, cur_token, cur_board = get_trello_config(env_path, reload_env=True)
    key_hint = " [Enter untuk pertahankan yang ada]" if cur_key else ""
    api_key = input(f"Masukkan TRELLO_API_KEY{key_hint}: ").strip() or cur_key
    if not api_key:
        print("Error: TRELLO_API_KEY tidak boleh kosong.", file=sys.stderr)
        return 1

    token_hint = " [Enter untuk pertahankan yang ada]" if cur_token else ""
    token = getpass.getpass(f"Masukkan TRELLO_TOKEN (input disembunyikan){token_hint}: ").strip() or cur_token
    if not token:
        print("Error: TRELLO_TOKEN tidak boleh kosong.", file=sys.stderr)
        return 1

    print("\nMenghubungkan ke Trello untuk mengambil daftar Board...")
    client = TrelloClient(api_key, token)
    try:
        boards = client.list_boards()
    except Exception as exc:
        print(f"Gagal terhubung ke Trello: {exc}", file=sys.stderr)
        return 1

    if not boards:
        print("Tidak ditemukan board Trello terbuka pada akun ini. Buat board dulu di Trello.", file=sys.stderr)
        return 1

    print("\nDaftar Board Trello Anda:")
    for idx, b in enumerate(boards, start=1):
        marker = " (aktif saat ini)" if b["id"] == cur_board else ""
        print(f"  [{idx}] {b['name']}{marker}\n      ID: {b['id']} | {b['url']}")

    board_id = ""
    while not board_id:
        choice = input(f"\nPilih nomor Board (1-{len(boards)}) atau tempel Board ID langsung: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(boards):
            selected = boards[int(choice) - 1]
            board_id = selected["id"]
            print(f"Board dipilih: {selected['name']} ({board_id})")
        elif len(choice) >= 8:
            board_id = choice
        else:
            print("Pilihan tidak valid, silakan coba lagi.")

    env_content = (
        "# Trello REST API credentials (generated by push_tc_to_trello.py --setup)\n"
        "# NEVER commit this file to Git!\n"
        f"TRELLO_API_KEY={api_key}\n"
        f"TRELLO_TOKEN={token}\n"
        f"TRELLO_BOARD_ID={board_id}\n"
    )
    env_path.write_text(env_content, encoding="utf-8")
    print(f"\nBerhasil disimpan ke {env_path}!")
    print("Mode Auto-Sync di VS Code sekarang siap bekerja otomatis setiap kali Anda menyimpan file TC.")
    return 0


def run_watch_loop(
    repo_root: Path,
    tc_files: list[Path],
    github_base: str,
    args: argparse.Namespace,
) -> int:
    env_path = repo_root / ".env"
    interval = max(0.5, args.interval)
    watched_names = ", ".join(p.name for p in tc_files)

    print(f"[{datetime.now().strftime('%H:%M:%S')}] Trello Auto-Sync Watcher aktif!")
    print(f"  Memantau file : {watched_names}")
    print(f"  Mode sync     : Full Sync setiap kali file disimpan (interval {interval:.1f}s)")
    print("  Tekan Ctrl+C untuk berhenti.\n", flush=True)

    waiting_for_env = False
    last_fingerprint: str | None = (
        compute_files_fingerprint(tc_files) if args.no_initial_sync else None
    )

    try:
        while True:
            api_key, token, board_id = get_trello_config(env_path, reload_env=True)
            if not (api_key and token and board_id):
                if not waiting_for_env:
                    print(
                        f"[{datetime.now().strftime('%H:%M:%S')}] Menunggu konfigurasi .env...\n"
                        "  Jalankan task VS Code 'Trello: Setup Kredensial (.env)' atau jalankan:\n"
                        "  python scripts\\push_tc_to_trello.py --setup\n"
                        "  Watcher akan otomatis mulai sinkronisasi begitu .env tersimpan.\n",
                        flush=True,
                    )
                    waiting_for_env = True
                time.sleep(interval)
                continue

            if waiting_for_env:
                print(
                    f"[{datetime.now().strftime('%H:%M:%S')}] Kredensial .env terdeteksi! Memulai sinkronisasi...",
                    flush=True,
                )
                waiting_for_env = False
                last_fingerprint = None

            current_fp = compute_files_fingerprint(tc_files)
            if current_fp != last_fingerprint:
                # Brief debounce so editor save finishes completely
                time.sleep(0.4)
                current_fp = compute_files_fingerprint(tc_files)
                ts = datetime.now().strftime("%H:%M:%S")
                reason = "Initial sync" if last_fingerprint is None else "Perubahan file terdeteksi"
                print(f"[{ts}] {reason} -> menjalankan Full Sync ke Trello...", flush=True)
                try:
                    tcs = load_filtered_test_cases(
                        tc_files, repo_root, args.module, args.status_filter, verbose=False
                    )
                    client = TrelloClient(api_key, token)
                    sync_to_trello(
                        client=client,
                        board_id=board_id,
                        test_cases=tcs,
                        github_base=github_base,
                        skip_evidence=args.skip_evidence,
                        max_upload_mb=args.max_upload_mb,
                        quiet_unchanged=True,
                    )
                    last_fingerprint = current_fp
                    print(f"[{datetime.now().strftime('%H:%M:%S')}] Menunggu perubahan berikutnya...\n", flush=True)
                except Exception as exc:
                    print(f"[{datetime.now().strftime('%H:%M:%S')}] [error] Sync gagal: {exc}", flush=True)
                    print("  Akan mencoba ulang saat file disimpan kembali.\n", flush=True)
                    last_fingerprint = current_fp

            time.sleep(interval)
    except KeyboardInterrupt:
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Trello Auto-Sync Watcher dihentikan.")
        return 0


def main() -> int:
    configure_console_encoding()
    args = parse_args()
    repo_root = Path(__file__).resolve().parent.parent
    env_path = repo_root / ".env"
    load_dotenv(env_path)

    if args.setup:
        return run_interactive_setup(repo_root)

    if args.list_boards:
        api_key, token, _ = get_trello_config(env_path)
        if not api_key or not token:
            print(
                "Error: TRELLO_API_KEY and TRELLO_TOKEN must be set in .env or environment.\n"
                "Tip: Run `python scripts/push_tc_to_trello.py --setup` for guided setup.",
                file=sys.stderr,
            )
            return 1
        client = TrelloClient(api_key, token)
        boards = client.list_boards()
        if not boards:
            print("No open boards found for this Trello account.")
            return 0
        print("Open Trello Boards:")
        for b in boards:
            print(f"  - {b['name']}\n    ID : {b['id']}\n    URL: {b['url']}")
        return 0

    tc_files = discover_tc_files(repo_root, args.files)
    github_base = detect_github_repo_base(repo_root)

    if args.watch:
        return run_watch_loop(repo_root, tc_files, github_base, args)

    all_tcs = load_filtered_test_cases(
        tc_files, repo_root, args.module, args.status_filter, verbose=True
    )

    if not all_tcs:
        print("No test cases to push.")
        return 0

    if args.dry_run:
        print_dry_run_summary(all_tcs, github_base, args.skip_evidence, args.max_upload_mb)
        return 0

    api_key, token, board_id = get_trello_config(env_path)

    missing = [
        name
        for name, val in (
            ("TRELLO_API_KEY", api_key),
            ("TRELLO_TOKEN", token),
            ("TRELLO_BOARD_ID", board_id),
        )
        if not val
    ]
    if missing:
        print(
            f"Error: Missing required configuration: {', '.join(missing)}.\n"
            "Run `python scripts/push_tc_to_trello.py --setup` or copy .env.example to .env.",
            file=sys.stderr,
        )
        return 1

    client = TrelloClient(api_key, token)
    sync_to_trello(
        client=client,
        board_id=board_id,
        test_cases=all_tcs,
        github_base=github_base,
        skip_evidence=args.skip_evidence,
        max_upload_mb=args.max_upload_mb,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
