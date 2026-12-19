import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "_date_days" in s:
    print("already"); sys.exit()
a = '        fact = fact.strip().rstrip(".")\n'
b = '        fact = _date_days(fact.strip().rstrip("."))\n'
assert s.count(a) == 1
s = s.replace(a, b)
a3 = "\n\ndef notice_fact(q):"
b3 = '''

def _date_days(fact):
    """'on Saturday' -> 'on Saturday 19/12/2026', 'tomorrow' -> 'tomorrow (18/12/2026)' - the code dates it, not the model."""
    from datetime import date, timedelta
    d = date.today()
    days = {(d + timedelta(days=i)).strftime("%A").lower(): (d + timedelta(days=i)).strftime("%d/%m/%Y") for i in range(1, 8)}
    fact = re.sub(r"\\b(tomorrow)\\b(?!\\s*\\(?\\d)", lambda m: "%s (%s)" % (m.group(1), (d + timedelta(days=1)).strftime("%d/%m/%Y")), fact, flags=re.I)
    return re.sub(r"\\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\\b(?!\\s*\\d)",
                  lambda m: "%s %s" % (m.group(1), days[m.group(1).lower()]), fact, flags=re.I)
''' + a3
assert s.count(a3) == 1
s = s.replace(a3, b3)
open(p, "w", encoding="utf-8").write(s); print("code dates")
