"""MEMORY-2 (17/12/2026): Jarvis long-term memory upgrade in jarvis_search_proxy.py. Idempotent.
  * Recall by MEANING: each remembered line gets a local embedding (Ollama, nomic-embed-text, cached in
    <memory>.emb.json); a question recalls lines that are close in meaning, not only ones sharing words.
  * NOTICED facts: a statement that is not a question or command ("my sister is visiting on Saturday") is checked
    20 s later (after Jarvis has answered, so it never slows a reply) by the local LLM; a lasting personal fact is
    saved as "DD/MM/YYYY: (noticed) ...". 'what do you remember' / 'forget ...' work on them like any other line.
usage: python3 patch_memory2.py jarvis_search_proxy.py"""
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
if "MEMORY-2" in s:
    print("already"); sys.exit()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)


NEW = r'''

# ---- MEMORY-2 (17/12/2026): recall by meaning + facts Jarvis notices by himself ----------------------------
EMBED_MODEL = os.environ.get("EMBED_MODEL", "nomic-embed-text")
NOTICE_MODEL = os.environ.get("NOTICE_MODEL", "qwen3:8b")
MEM_SIM = float(os.environ.get("MEM_SIM", "0.62"))          # cosine needed for a meaning match
NOTICE_DELAY = float(os.environ.get("NOTICE_DELAY", "20"))
_emb_lock = threading.Lock()


def _ollama_json(path, payload, timeout=60):
    r = urllib.request.Request(OLLAMA + path, json.dumps(payload).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=timeout) as resp:
        return json.load(resp)


def _embed(texts):
    return _ollama_json("/api/embed", {"model": EMBED_MODEL, "input": texts, "keep_alive": "30m"}).get("embeddings") or []


def _cos(a, b):
    num = sum(x * y for x, y in zip(a, b))
    da = sum(x * x for x in a) ** 0.5
    db = sum(y * y for y in b) ** 0.5
    return num / (da * db) if da and db else 0.0


def _memory_vectors(lines):
    """{line: vector} for every memory line; new lines are embedded once and cached beside the memory file."""
    path = MEMORY + ".emb.json"
    with _emb_lock:
        try:
            cache = json.load(open(path, encoding="utf-8"))
        except (OSError, ValueError):
            cache = {}
        missing = [l for l in lines if l not in cache]
        if missing:
            for l, v in zip(missing, _embed(["search_document: " + l for l in missing])):
                cache[l] = v
            cache = {l: cache[l] for l in lines if l in cache}
            tmp = path + ".tmp"
            json.dump(cache, open(tmp, "w", encoding="utf-8"))
            os.replace(tmp, path)
        return cache


def memory_semantic(q, lines):
    """[(score, line)] of memory lines close in meaning to the question q."""
    if not lines:
        return []
    try:
        vecs = _memory_vectors(lines)
        qv = _embed(["search_query: " + q])[0]
    except Exception as e:  # noqa: BLE001 - recall by words still works
        log.info("memory meaning: %s", e)
        return []
    out = [(_cos(qv, vecs[l]), l) for l in lines if l in vecs]
    return sorted([h for h in out if h[0] >= MEM_SIM], reverse=True)


NOTICE_PROMPT = (
    "You read one sentence that someone in the household said to their voice assistant. Decide whether it tells a "
    "LASTING PERSONAL fact worth remembering for later: people and family, plans or visits with a day or date, "
    "appointments, where something is kept, birthdays, likes and dislikes, a household routine.\n"
    "NOT facts: questions, commands to devices or music, greetings, thanks, chit-chat, jokes, facts about the world, "
    "anything that sounds like a TV or radio, half sentences.\n"
    "Today is %s. Turn relative days into dates (e.g. 'on Saturday' -> 'on Saturday 20/12/2026').\n"
    'Reply with JSON only: {"fact": "<the fact, short, in the speaker\'s own words, I/my = the speaker>"} '
    'or {"fact": null}.')


def notice_fact(q):
    """Background: save a lasting personal fact from a plain statement (MEMORY-2)."""
    try:
        t = q.strip()
        if (len(t.split()) < 5 or t.endswith("?") or REMEMBER_RE.match(t) or FORGET_RE.match(t) or MEMLIST_RE.match(t)
                or re.match(r"^\W*(jarvis\W+)?(what|who|where|when|why|how|is|are|can|could|will|would|do|does|did|"
                            r"turn|switch|set|play|stop|put|add|open|close|start|tell|show|call|lock|dim)\b", t, re.I)):
            return
        time.sleep(NOTICE_DELAY)                     # after Jarvis has answered: never slows a reply
        r = _ollama_json("/api/chat", {
            "model": NOTICE_MODEL, "stream": False, "think": False, "format": "json", "keep_alive": -1,
            "options": {"temperature": 0},
            "messages": [{"role": "system", "content": NOTICE_PROMPT % time.strftime("%A %d/%m/%Y")},
                         {"role": "user", "content": t}]}, timeout=120)
        fact = (json.loads((r.get("message") or {}).get("content") or "{}") or {}).get("fact")
        if not fact or not isinstance(fact, str) or len(fact) < 6:
            return
        fact = fact.strip().rstrip(".")
        lines = memory_lines()
        if any(sc >= 0.9 for sc, _ in memory_semantic(fact, lines)):
            log.info("memory noticed (already known): %r", fact[:80])
            return
        with _mem_lock:
            lines = memory_lines()
            lines.append("%s: (noticed) %s" % (time.strftime("%d/%m/%Y"), fact))
            _memory_write(lines)
        log.info("memory noticed + %r (from %r)", fact[:80], t[:80])
    except Exception as e:  # noqa: BLE001
        log.info("memory notice: %s", e)
'''

# 1) helpers after memory_command's block (before memory_context)
rep("\n\ndef memory_context(q):\n", NEW + "\n\ndef memory_context(q):\n")

# 2) memory_context: words OR meaning
rep("""    hits.sort(key=lambda h: -h[0])
    return [("Something the user told you to remember (date first; 'I' and 'my' mean the user)", l)
            for _, l in hits[:3]]""", """    hits.sort(key=lambda h: -h[0])
    seen = [l for _, l in hits[:3]]
    for sc, l in memory_semantic(q, memory_lines()):     # MEMORY-2: close in meaning
        if l not in seen and len(seen) < 4:
            seen.append(l)
    return [("Something the user told you to remember (date first; 'I' and 'my' mean the user)", l)
            for l in seen]""")
# memory_context returns early when the question has no content words - keep meaning recall out of that path (fine)

# 3) notice facts in the background for every user turn the LLM sees
rep("""    q = (last_user.get("content") or "").strip()
""", """    q = (last_user.get("content") or "").strip()
    threading.Thread(target=notice_fact, args=(q,), daemon=True).start()   # MEMORY-2
""")
open(p, "w", encoding="utf-8").write(s)
print("patched")
