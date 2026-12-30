import argparse
from datetime import date
import json
from pathlib import Path

PRIVILEGED={"global administrator","user administrator","privileged role administrator","conditional access administrator","authentication administrator","security administrator"}
def review(data):
    as_of=date.fromisoformat(data["as_of"])
    results=[]
    for user in data["users"]:
        roles={r.casefold() for r in user["roles"]}
        privileged=bool(roles & PRIVILEGED)
        def add(finding,severity):
            results.append({"identity":user["name"],"finding":finding,"severity":severity})
        if privileged and not user["enabled"]:
            add("disabled_identity_retains_privilege","medium")
        if privileged and user["enabled"] and not user["mfa_ready"]:
            add("privileged_identity_not_mfa_ready","high")
        if user["enabled"] and user["type"]=="contractor" and user["expires"] and date.fromisoformat(user["expires"])<as_of:
            add("expired_contractor_still_enabled","high")
    return results

def main():
    parser=argparse.ArgumentParser(description="Offline synthetic identity review")
    parser.add_argument("inventory",type=Path)
    args=parser.parse_args()
    print(json.dumps(review(json.loads(args.inventory.read_text())),indent=2))
if __name__=="__main__":
    main()
