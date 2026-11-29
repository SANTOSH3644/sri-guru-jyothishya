app.py
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Sri Guru Jyothishya</title>

<style>
body {
    margin: 0;
    font-family: Arial, sans-serif;
    text-align: center;
    background: #fff4dc;
    color: #593600;
}
header {
    background: #713313;
    color: white;
    padding: 35px 15px;
}
nav {
    background: #a66b22;
    padding: 15px;
}
nav a {
    color: white;
    margin: 12px;
    text-decoration: none;
}
section {
    padding: 35px 15px;
}
.card {
    background: white;
    margin: 15px auto;
    padding: 22px;
    max-width: 650px;
    border-radius: 12px;
}
.contact {
    display: inline-block;
    background: #168b45;
    color: white;
    padding: 14px 22px;
    border-radius: 8px;
    text-decoration: none;
}
</style>
</head>

<body>
<header>
<h1>ಶ್ರೀ ಗುರು ಜ್ಯೋತಿಷ್ಯ</h1>
<h2>Sri Guru Jyothishya</h2>
<h3>Pandit Santhosh Bhatt</h3>
<p>Welcome to Our Astrology Services</p>
</header>

<nav>
<a href="#about">About Us</a>
<a href="#services">Services</a>
<a href="#contact">Contact</a>
</nav>

<section id="about">
<div class="card">
<h2>ನಮ್ಮ ಜ್ಯೋತಿಷ್ಯ ಸೇವೆಗೆ ಸ್ವಾಗತ</h2>
<h2>Welcome to Sri Guru Jyothishya</h2>
<p>Get astrology guidance for your concerns.</p>
</div>
</section>

<section id="services">
<h2>Our Astrology Services</h2>
<div class="card">Love and Marriage Guidance</div>
<div class="card">Family Guidance</div>
<div class="card">Career Guidance</div>
<div class="card">Astrology Consultation</div>
</section>

<section id="contact">
<h2>Contact Pandit Santhosh Bhatt</h2>
<a class="contact" href="https://wa.me/919901005534">
WhatsApp: 9901005534
</a>
<p><a href="tel:+919901005534">Call Us</a></p>
</section>

</body>
</html>
"""

if __name__ == "__main__":
    app.run(debug=True)
