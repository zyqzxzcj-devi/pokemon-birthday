import os, base64, json, requests

REF_DIR = r"C:\Users\Administrator\Nex_Output\projects\pokemon-birthday\assets\references"
MINIMAX_KEY = os.environ.get("MINIMAX_API_KEY", "")

if not MINIMAX_KEY:
    print("MINIMAX_API_KEY not set!")
    exit(1)

def img_to_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def analyze_image(path):
    b64 = img_to_base64(path)
    data_url = f"data:image/png;base64,{b64}"
    
    payload = {
        "model": "M3",
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "请描述这张图片的内容。它是什么宝可梦？什么形态（初始/一段/二段/Mega）？风格是怎样的（像素风/普通/其他）？背景是什么颜色？"},
                    {"type": "image_url", "image_url": {"url": data_url}}
                ]
            }
        ],
        "max_tokens": 300
    }
    
    headers = {
        "Authorization": f"Bearer {MINIMAX_KEY}",
        "Content-Type": "application/json"
    }
    
    resp = requests.post("https://api.minimax.chat/v1/chat/completions", 
                         headers=headers, json=payload, timeout=60)
    result = resp.json()
    return result["choices"][0]["message"]["content"]

# Get all PNG files sorted by filename
files = sorted([f for f in os.listdir(REF_DIR) if f.endswith(('.PNG', '.png', '.JPG', '.jpg'))])

print(f"共 {len(files)} 张图片\n")
print("=" * 60)

for fname in files:
    fpath = os.path.join(REF_DIR, fname)
    size = os.path.getsize(fpath)
    print(f"\n📷 {fname} ({size//1024}KB)")
    try:
        desc = analyze_image(fpath)
        print(f"   → {desc[:200]}")
    except Exception as e:
        print(f"   ❌ 识别失败: {e}")
    print("-" * 40)