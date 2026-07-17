import os, base64

REF_DIR = r'C:\Users\Administrator\Nex_Output\projects\pokemon-birthday\assets\references'
OUTPUT = r'C:\Users\Administrator\Nex_Output\projects\pokemon-birthday\assets\preview.html'

files = sorted([f for f in os.listdir(REF_DIR) if f.upper().endswith(('.PNG', '.JPG'))])

cards = []
for f in files:
    fpath = os.path.join(REF_DIR, f)
    size_kb = os.path.getsize(fpath) // 1024
    with open(fpath, 'rb') as imgf:
        b64 = base64.b64encode(imgf.read()).decode()
    ext = f.split('.')[-1].lower()
    mime = 'image/jpeg' if ext == 'jpg' else 'image/png'
    data_url = f'data:{mime};base64,{b64}'
    cards.append(f'  <div class="card"><img src="{data_url}" loading="lazy"><div class="name">{f}</div><div class="size">{size_kb}KB</div></div>')

html = f'''<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"><title>素材预览</title>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ background:#111; color:#eee; font-family:sans-serif; padding:20px; }}
h1 {{ margin-bottom:20px; color:#fbbf24; }}
h2 {{ color:rgba(255,255,255,0.6); margin:20px 0 10px; font-size:16px; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(200px,1fr)); gap:12px; }}
.card {{ background:#1a1a2e; border-radius:8px; padding:10px; text-align:center; }}
.card img {{ width:100%; border-radius:4px; background:#000; }}
.card .name {{ margin-top:6px; font-size:12px; color:rgba(255,255,255,0.7); }}
.card .size {{ font-size:11px; color:rgba(255,255,255,0.4); }}
</style>
</head>
<body>
<h1>📦 宝可梦素材预览（共{len(files)}张）</h1>
<h2>📁 旧图组（21张）</h2>
<div class="grid">
{chr(10).join(cards[:23])}
</div>
<h2>📁 新图组（7张）</h2>
<div class="grid">
{chr(10).join(cards[23:])}
</div>
</body>
</html>'''

with open(OUTPUT, 'w', encoding='utf-8') as f:
    f.write(html)

print(f'✅ 预览文件已生成: {OUTPUT}')
print(f'共 {len(files)} 张图片内嵌')