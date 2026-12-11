from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
from html import escape
from model import analyze
SAMPLE="Urgent account suspension verify your password now"
def page(message="", result=None, error=""):
    output=""
    if result:
        output=f'<section><small>ANALYSIS RESULT</small><h2>{result["label"]}</h2><strong>{result["score"]:.1%}</strong><p>Model phishing score</p><progress max="1" value="{result["score"]}"></progress><p>Warning signs: {escape(", ".join(result["flags"]) or "None detected")}</p><p>Verify the sender through a trusted channel.</p></section>'
    return f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>PhishGuard AI</title><style>
    *{{box-sizing:border-box}}body{{font:18px Arial;background:#101d30;color:#ecf5ff;margin:0}}main{{max-width:850px;margin:auto;padding:36px}}h1{{font-size:44px;margin:10px 0}}small{{color:#69dacd;letter-spacing:2px}}textarea{{width:100%;height:120px;padding:16px;font:inherit;background:#f1f5f9;border:0;border-radius:8px}}button{{background:#69dacd;color:#102334;padding:12px 22px;border:0;border-radius:8px;font:bold 17px Arial;cursor:pointer}}section{{background:#20344d;padding:20px;border-radius:12px;margin-top:24px}}h2{{margin:10px 0}}strong{{font-size:42px;color:#69dacd}}progress{{width:100%;accent-color:#69dacd}}footer{{font-size:15px;color:#b9c7d7;margin-top:24px}}a{{color:#69dacd}}
    </style><main><small>EMAIL SECURITY LAB</small><h1>PhishGuard AI</h1><p>Screen an email for possible phishing.</p><form method="post"><label for="email">Email body</label><p><textarea id="email" name="email" maxlength="10000" required>{escape(message)}</textarea></p><button>Analyze email</button> <a href="/?sample=1">Try a fictional sample</a></form><p>{escape(error)}</p>{output}<footer>Educational prototype using fictional training data. Scores are not calibrated real-world risk estimates. Links are never opened.</footer></main></html>'''
class Handler(BaseHTTPRequestHandler):
    def respond(self,body,status=200):
        self.send_response(status);self.send_header("Content-Type","text/html; charset=utf-8");self.end_headers();self.wfile.write(body.encode())
    def do_GET(self):
        self.respond(page(SAMPLE if self.path=="/?sample=1" else ""))
    def do_POST(self):
        n=int(self.headers.get("Content-Length","0"))
        if n>100000: return self.respond(page(error="Message too large."),413)
        msg=parse_qs(self.rfile.read(n).decode()).get("email",[""])[0]
        try: self.respond(page(msg,analyze(msg)))
        except ValueError as e: self.respond(page(msg,error=str(e)),400)
if __name__=="__main__":
    print("Open http://127.0.0.1:8000")
    HTTPServer(("127.0.0.1",8000),Handler).serve_forever()
