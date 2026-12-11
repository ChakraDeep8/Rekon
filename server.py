from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import json, sqlite3, threading, webbrowser

ROOT = Path(__file__).resolve().parent
DB = ROOT / 'expense-claims.sqlite3'
LOCK = threading.Lock()
MAX_BODY = 8 * 1024 * 1024

def connect():
    conn = sqlite3.connect(DB, timeout=15)
    conn.execute('CREATE TABLE IF NOT EXISTS claims (id TEXT PRIMARY KEY, data TEXT NOT NULL)')
    conn.execute('CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL)')
    return conn

def read_state():
    with LOCK, connect() as conn:
        row = conn.execute("SELECT value FROM settings WHERE key='state'").fetchone()
        if row is None: return None
        state = json.loads(row[0])
        state['claims'] = [json.loads(r[0]) for r in conn.execute('SELECT data FROM claims ORDER BY rowid')]
        return state

def save_state(state):
    if not isinstance(state, dict) or not isinstance(state.get('categories'), list) or not isinstance(state.get('claims'), list): raise ValueError('Invalid claim data')
    ids=set()
    for claim in state['claims']:
        if not isinstance(claim,dict) or not isinstance(claim.get('id'),str) or not claim['id'] or claim['id'] in ids or not isinstance(claim.get('fields'),dict) or not isinstance(claim.get('items'),list): raise ValueError('Invalid or duplicate claim')
        ids.add(claim['id'])
        for item in claim['items']:
            if not isinstance(item,dict) or not isinstance(item.get('cents'),int) or isinstance(item['cents'],bool) or item['cents'] < 0 or not isinstance(item.get('category'),str): raise ValueError('Invalid expense')
    settings = {k:v for k,v in state.items() if k != 'claims'}
    with LOCK, connect() as conn:
        conn.execute('DELETE FROM claims')
        conn.executemany('INSERT INTO claims (id,data) VALUES (?,?)', [(c['id'],json.dumps(c,ensure_ascii=False)) for c in state['claims']])
        conn.execute("INSERT INTO settings(key,value) VALUES('state',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (json.dumps(settings,ensure_ascii=False),))

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs): super().__init__(*args, directory=str(ROOT), **kwargs)
    def send_json(self,status,obj):
        data=json.dumps(obj,ensure_ascii=False).encode('utf-8');self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
    def do_GET(self):
        path=urlsplit(self.path).path
        if path=='/api/state':
            try:self.send_json(200,{'state':read_state()})
            except Exception:self.send_json(500,{'error':'Could not read the database.'})
        elif path in ('/', '/index.html', '/app.js'):super().do_GET()
        else:self.send_error(404)
    def do_POST(self):
        if urlsplit(self.path).path!='/api/state':return self.send_error(404)
        origin=self.headers.get('Origin','')
        if origin != f'http://{self.headers.get("Host", "")}':return self.send_json(403,{'error':'Invalid request origin.'})
        try:
            size=int(self.headers.get('Content-Length','0'))
            if size<=0 or size>MAX_BODY:raise ValueError('Invalid request size')
            state=json.loads(self.rfile.read(size));save_state(state);self.send_json(200,{'ok':True})
        except (ValueError,TypeError,KeyError,json.JSONDecodeError) as e:self.send_json(400,{'error':str(e)})
        except Exception:self.send_json(500,{'error':'Could not write to the database.'})

if __name__=='__main__':
    server=ThreadingHTTPServer(('127.0.0.1',8765),Handler)
    print('Expense claims: http://127.0.0.1:8765/ (keep this window open)',flush=True)
    webbrowser.open('http://127.0.0.1:8765/')
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
