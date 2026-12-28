#!/usr/bin/env python3
import os
import re
import sys
import time
import json
import urllib.parse
import urllib.request
from pathlib import Path
from dataclasses import dataclass, field

TRELLO_API_BASE = "https://api.trello.com/1"

@dataclass
class TestCase:
    tc_id: str
    title: str
    module_group: str
    status: str = "Not Executed"
    module_feature: str = ""
    tc_type: str = ""
    priority: str = ""
    evidences: list = field(default_factory=list)

class TrelloClient:
    def __init__(self, api_key, token):
        self.api_key = api_key
        self.token = token

    def request(self, method, path, query=None, data=None):
        params = {"key": self.api_key, "token": self.token}
        if query: params.update(query)
        url = f"{TRELLO_API_BASE}{path}?{urllib.parse.urlencode(params)}"
        req = urllib.request.Request(url, data=data, method=method)
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode())

    def ensure_list(self, board_id, name):
        lists = self.request("GET", f"/boards/{board_id}/lists")
        for l in lists:
            if l["name"].lower() == name.lower(): return l["id"]
        return self.request("POST", f"/boards/{board_id}/lists", query={"name": name, "pos": "bottom"})["id"]

    def get_cards(self, board_id):
        return self.request("GET", f"/boards/{board_id}/cards")

    def create_card(self, list_id, name, desc):
        return self.request("POST", "/cards", query={"idList": list_id, "name": name, "desc": desc})

    def update_card(self, card_id, list_id, name, desc):
        return self.request("PUT", f"/cards/{card_id}", query={"idList": list_id, "name": name, "desc": desc})

def parse_md(path):
    content = path.read_text(encoding="utf-8")
    tcs = []
    # Pattern for Partner's format
    id_match = re.search(r"\*\*TC ID:\*\*\s*(TC-[A-Z0-9-]+)", content)
    module_match = re.search(r"\*\*Module:\*\*\s*(.+)", content)
    scenario_match = re.search(r"\*\*Test Scenario:\*\*\s*(.+)", content)
    status_match = re.search(r"\*\*Status:\*\*\s*(.+)", content)
    
    if id_match:
        tc_id = id_match.group(1).strip()
        title = scenario_match.group(1).strip() if scenario_match else f"Test Case {tc_id}"
        module = module_match.group(1).strip() if module_match else "General"
        status = status_match.group(1).strip() if status_match else "Not Executed"
        tcs.append(TestCase(tc_id=tc_id, title=title, module_group=module, status=status))
    
    # Pattern for Unified format (### TC-...)
    for m in re.finditer(r"###\s+(TC-[A-Z0-9-]+)\s*[—–-]\s*(.+)", content):
        tc_id = m.group(1).strip()
        title = m.group(2).strip()
        # Simple heuristic for unified module
        module = "Onboarding" if "LOG" in tc_id or "SGN" in tc_id else "Exercise" if "EXC" in tc_id else "Premium" if "PRM" in tc_id else "General"
        tcs.append(TestCase(tc_id=tc_id, title=title, module_group=module))
        
    return tcs

def main():
    api_key = os.environ.get("TRELLO_API_KEY")
    token = os.environ.get("TRELLO_TOKEN")
    board_id = os.environ.get("TRELLO_BOARD_ID")
    
    if not all([api_key, token, board_id]):
        print("Missing Trello Credentials")
        return

    client = TrelloClient(api_key, token)
    repo_root = Path(__file__).resolve().parent.parent
    
    files = list(repo_root.rglob("*.md"))
    all_tcs = []
    for f in files:
        if "Template" in f.name or ".github" in str(f): continue
        all_tcs.extend(parse_md(f))

    existing_cards = client.get_cards(board_id)
    card_map = {}
    for c in existing_cards:
        m = re.match(r"^\[(TC-[A-Z0-9-]+)\]", c["name"])
        if m: card_map[m.group(1)] = c

    for tc in all_tcs:
        list_id = client.ensure_list(board_id, tc.module_group)
        name = f"[{tc.tc_id}] {tc.title}"
        desc = f"Status: {tc.status}\nModule: {tc.module_group}"
        
        if tc.tc_id in card_map:
            client.update_card(card_map[tc.tc_id]["id"], list_id, name, desc)
            print(f"Updated {tc.tc_id}")
        else:
            client.create_card(list_id, name, desc)
            print(f"Created {tc.tc_id}")

if __name__ == "__main__":
    main()
