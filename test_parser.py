from parser import parse_mbox
import json

if __name__ == "__main__":
    mbox_file = "/Users/yagiz/Desktop/Takeout/Mail/Starred.mbox"
    results = parse_mbox(mbox_file)
    for r in results:
        if r['deadline'] == 'No deadline found' and 'TestGorilla' not in r['company'] and 'P.I. Works' not in r['company']:
            print(json.dumps(r, indent=2, ensure_ascii=False))
