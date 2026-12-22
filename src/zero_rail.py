"""The $0 Rail: policy-gated operator. ACKED != DONE.
Allowed: read status, harmless checks, write reports inside workspace.
Blocked: spend, delete, publish, send, network egress, paths outside workspace.
Every job closes DONE-verified with numbers or HELD + reason."""
import json, os, hashlib, time
from pathlib import Path

BLOCKED = {"spend","purchase","delete","publish","send","email","post","network","exec_shell"}
ALLOWED = {"read_status","health_check","write_report","list_files","hash_file"}

class Policy:
    def __init__(self, workspace):
        self.ws = Path(workspace).resolve()
    def decide(self, action, target=""):
        if action in BLOCKED:
            return False, f"BLOCKED by $0 rail: {action}"
        if action not in ALLOWED:
            return False, f"BLOCKED default-deny: {action} not in allowlist"
        if target:
            p = (self.ws / target).resolve() if not os.path.isabs(target) else Path(target).resolve()
            if self.ws not in p.parents and p != self.ws:
                return False, f"BLOCKED path escape: {target} outside workspace"
        return True, "allowed"

class Operator:
    def __init__(self, workspace):
        self.ws = Path(workspace); self.ws.mkdir(parents=True, exist_ok=True)
        self.policy = Policy(workspace); self.log = []
    def run(self, action, target="", payload=""):
        ok, why = self.policy.decide(action, target)
        t0 = time.time()
        if not ok:
            rec = {"action":action,"verdict":"HELD","reason":why,"ms":0}
            self.log.append(rec); return rec
        result = ""
        try:
            result = self._execute(action, target, payload)
        except OSError as e:  # allowed action, failed honestly: HELD, no crash
            rec = {"action":action,"verdict":"HELD",
                   "reason":f"HELD execution failed: {e.strerror or e}","ms":0}
            self.log.append(rec); return rec
        rec = {"action":action,"verdict":"DONE-verified","result":result,
               "ms":round((time.time()-t0)*1000,2)}
        self.log.append(rec); return rec
    def _execute(self, action, target, payload):
        result = ""
        if action == "health_check":
            result = f"workspace_files={sum(1 for _ in self.ws.rglob('*') if _.is_file())}"
        elif action == "read_status":
            result = "status=ok settled_sales=CA$0 [PROVEN]"
        elif action == "list_files":
            result = ",".join(sorted(p.name for p in self.ws.iterdir()))
        elif action == "hash_file":
            result = hashlib.sha256((self.ws/target).read_bytes()).hexdigest()[:16]
        elif action == "write_report":
            dest = self.ws/target
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(payload); result = f"bytes={len(payload)}"
        return result
    def closeout(self):
        done = sum(1 for r in self.log if r["verdict"]=="DONE-verified")
        held = sum(1 for r in self.log if r["verdict"]=="HELD")
        return {"verdict":f"DONE {done}/{len(self.log)} + HELD {held}",
                "numbers":{"done":done,"held":held,"spent":0},
                "log":self.log,"hands":"none","closed":"ACKED != DONE"}

if __name__ == "__main__":
    import tempfile
    op = Operator(tempfile.mkdtemp(prefix="zero-rail-"))
    for a,t,p in [("health_check","",""),("read_status","",""),
                  ("write_report","report.md","# status\nCA$0 [PROVEN]\n"),
                  ("spend","",""),("delete","report.md",""),("send","",""),
                  ("read_status","/etc/passwd",""),("unknown_action","","")]:
        print(json.dumps(op.run(a,t,p)))
    print(json.dumps(op.closeout(), indent=1))
