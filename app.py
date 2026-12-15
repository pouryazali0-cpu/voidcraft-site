
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VoidCraft | Minecraft Server</title>
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    font-family: Tahoma, sans-serif;
    background: #080d18;
    color: white;
}
header {
    padding: 24px 8%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #17243a;
}
.logo { color: #39c5ff; font-size: 27px; font-weight: bold; }
nav a { color: #c8d6e8; text-decoration: none; margin-right: 22px; }
.hero {
    text-align: center;
    padding: 100px 20px 80px;
    background: radial-gradient(ellipse at top, #12345a, #080d18 70%);
}
h1 { font-size: 55px; margin: 0 0 20px; }
h1 span { color: #39c5ff; }
.hero p { color: #b4c5d8; font-size: 18px; line-height: 2; }
.status {
    display: inline-block;
    margin: 20px;
    padding: 12px 24px;
    background: #102c29;
    border: 1px solid #1eaa80;
    border-radius: 30px;
    color: #5cf0b5;
}
.card {
    max-width: 650px;
    margin: 20px auto;
    padding: 30px;
    background: #111b2b;
    border: 1px solid #233750;
    border-radius: 18px;
}
.address {
    direction: ltr;
    font-size: 22px;
    color: #54d4ff;
    margin: 15px;
    overflow-wrap: anywhere;
}
button {
    background: #168bd0;
    color: white;
    border: 0;
    border-radius: 9px;
    padding: 13px 25px;
    font-size: 16px;
    cursor: pointer;
}
button:hover { background: #26a9f5; }
section { text-align: center; padding: 35px 20px; }
footer {
    text-align: center;
    padding: 30px;
    color: #8294aa;
    border-top: 1px solid #17243a;
}
</style>
</head>
<body>
<header>
    <div class="logo">VOIDCRAFT</div>
    <nav>
        <a href="#home">خانه</a>
        <a href="#join">ورود به سرور</a>
        <a href="#about">درباره ما</a>
    </nav>
</header>

<div class="hero" id="home">
    <h1>به دنیای <span>VoidCraft</span> خوش آمدی</h1>
    <p>ماجراجویی، بقا و نقش‌آفرینی در دنیایی متفاوت!</p>
    <div class="status">● سرور آماده اتصال در شبکه محلی</div>
</div>

<section id="join">
    <div class="card">
        <h2>ورود به سرور</h2>
        <p>آدرس فعلی شبکه محلی:</p>
        <div class="address" id="ip">192.168.10.8</div>
        <p>Port: 19132 (UDP)</p>
        <button onclick="copyIP()">کپی آدرس</button>
        <p id="message"></p>
    </div>
</section>

<section id="about">
    <h2>درباره VoidCraft</h2>
    <p>یک دنیای Minecraft Bedrock برای ساختن ماجراجویی‌های جدید.</p>
</section>

<footer>© 2026 VoidCraft - All Rights Reserved</footer>

<script>
function copyIP() {
    navigator.clipboard.writeText("192.168.10.8")
    .then(() => document.getElementById("message").innerText =
    "آدرس کپی شد!");
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
