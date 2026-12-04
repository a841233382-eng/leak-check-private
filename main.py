from fastapi import FastAPI
from fastapi.responses import HTMLResponse

# Standalone demonstration: never reads the upstream personal-information database.
app = FastAPI(title="Leak Check | 安全演示", version="1.0", docs_url=None, redoc_url=None, openapi_url=None)

PAGE = """<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Leak Check · 安全演示</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f6fa;color:#182337;font:16px/1.7 system-ui,sans-serif}main{max-width:650px;margin:10vh auto;padding:24px}section{background:white;border:1px solid #e2e7ef;border-radius:18px;padding:30px}h1{font-size:32px;line-height:1.2;margin:8px 0 12px}small{color:#52637b}label{display:block;margin:24px 0 8px;font-weight:600}select,button{font:inherit;width:100%;padding:12px;border-radius:8px}select{border:1px solid #c8d1e0;background:white;color:#182337}button{margin-top:12px;background:#173d76;color:white;border:0;cursor:pointer}#result{margin-top:20px;padding:14px;background:#eef2f8;border-radius:8px;min-height:56px}footer{color:#52637b;font-size:13px;margin-top:18px}a{color:#173d76}</style></head>
<body><main><section><small>PRIVACY &amp; SECURITY / DEMO</small><h1>个人信息安全自查</h1><p>这是仅使用虚构记录的部署演示。不会查询真实身份、手机号、邮箱或任何外部数据库。</p><label for="sample">选择演示场景</label><select id="sample"><option value="found">示例 A：模拟发现泄漏</option><option value="clear">示例 B：模拟未发现泄漏</option></select><button id="check">运行演示检查</button><div id="result" role="status" aria-live="polite">请选择示例并运行检查。</div><footer>示例结果不代表真实安全状态。真实邮箱泄漏自查可使用 <a href="https://haveibeenpwned.com/" rel="noopener noreferrer">Have I Been Pwned</a>。</footer></section></main>
<script>document.getElementById('check').addEventListener('click',()=>{const found=document.getElementById('sample').value==='found';document.getElementById('result').textContent=found?'模拟结果：发现 1 条虚构泄漏记录。建议修改受影响的密码，并启用多因素认证。':'模拟结果：未发现虚构泄漏记录。这不证明真实账号安全。';});</script></body></html>"""

@app.get("/", response_class=HTMLResponse)
def home():
    return HTMLResponse(PAGE, headers={"Cache-Control": "no-store", "X-Content-Type-Options": "nosniff"})

@app.get("/health")
def health():
    return {"status": "ok", "mode": "synthetic-demo"}
