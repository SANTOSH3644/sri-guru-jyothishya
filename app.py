from flask import Flask, render_template_string, request, redirect
from urllib.parse import quote

app = Flask(__name__)

PHONE = "9901005534"
WHATSAPP = "https://wa.me/919901005534"

STYLE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<meta name="google-site-verification"
content="sd0xquY7PhwEy6BBhZsSGWToDBp7_GAUCFHvxWJHaNc" />

<title>Sri Guru Jyothishya | Pandit Santhosh Bhatt</title>

<meta name="description"
content="Sri Guru Jyothishya offers traditional astrology consultation, Kundali matching, horoscope reading and personal guidance by Pandit Santhosh Bhatt.">

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    font-family: Arial, sans-serif;
    color: #593600;
    background: #fff8e8;
    background-image: url('/static/Gods.png');
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

header {
    background: linear-gradient(135deg,#65300d,#a86619);
    color: white;
    text-align: center;
    padding: 28px 12px;
}

header h1 { margin: 8px; }

nav {
    background: #af8700;
    padding: 15px 8px;
    text-align: center;
}

nav a {
    display: inline-block;
    color: white;
    text-decoration: none;
    margin: 6px 10px;
    font-weight: bold;
}

.hero {
    text-align: center;
    padding: 25px 15px;
    background: #fff0ca;
}

.hero img {
    width: 100%;
    max-width: 850px;
    border-radius: 15px;
    border: 4px solid #c49a32;
}

section {
    padding: 25px;
    margin: 20px auto;
    max-width: 1050px;
    background: #fffdf6;
    border: 1px solid #d7b35b;
    border-radius: 12px;
}

h2 { color: #8b4513; }

.service {
    background: #fff8e8;
    border: 1px solid #d2a64a;
    border-radius: 10px;
    padding: 18px;
    margin: 12px 0;
}

.button {
    display: inline-block;
    background: #8b4513;
    color: white;
    padding: 13px 20px;
    margin: 8px 5px;
    border-radius: 7px;
    text-decoration: none;
    font-weight: bold;
    border: none;
    cursor: pointer;
}

.whatsapp { background: #218c43; }

input, select, textarea {
    width: 100%;
    padding: 12px;
    margin: 8px 0 16px;
    border: 1px solid #c49a32;
    border-radius: 7px;
    font-size: 16px;
}

label { font-weight: bold; }

footer {
    background: #593600;
    color: white;
    padding: 22px;
    text-align: center;
}

footer a {
    color: #ffe5a0;
    margin: 8px;
}

@media(max-width:600px) {
    section { margin: 12px; padding: 18px; }
    nav a { margin: 7px; }
}
</style>
</head>

<body>

<header>
    <h1>ಶ್ರೀ ಗುರು ರಾಘವೇಂದ್ರ ಜ್ಯೋತಿಷ್ಯ</h1>
    <h1>Sri Guru Jyothishya</h1>
    <h3>Pandit Santhosh Bhatt</h3>
    <p>Traditional Astrology Guidance and Consultation</p>
</header>

<nav>
    <a href="/">Home</a>
    <a href="/#about">About Us</a>
    <a href="/#services">Services</a>
    <a href="/#consultation">Consultation</a>
    <a href="/#contact">Contact</a>
</nav>

<div class="hero">
    <img src="/static/Gods.png"
         alt="Sri Raghavendra Swamy and Lord Ganesha">
    <h2>Welcome to Sri Guru Jyothishya</h2>
    <h3>ಶ್ರೀ ಗುರು ಜ್ಯೋತಿಷ್ಯ ಸೇವೆಗೆ ಸ್ವಾಗತ</h3>
    <p>Astrology consultation and traditional guidance by Pandit Santhosh Bhatt.</p>

    <a class="button whatsapp"
       href="https://wa.me/919901005534">
       WhatsApp Consultation
    </a>

    <a class="button" href="tel:+919901005534">
       Call Now
    </a>
</div>

<section id="about">
    <h2>About Us | ನಮ್ಮ ಬಗ್ಗೆ</h2>

    <p>
    Sri Guru Jyothishya provides traditional astrology
    consultation and personal guidance by Pandit Santhosh Bhatt.
    </p>

    <p>
    Our aim is to listen to your concerns and provide
    guidance with care, respect and confidentiality.
    </p>

    <p>
    ನಿಮ್ಮ ಜೀವನದ ವಿವಿಧ ಸಮಸ್ಯೆಗಳ ಕುರಿತು ಸಾಂಪ್ರದಾಯಿಕ
    ಜ್ಯೋತಿಷ್ಯ ಮಾರ್ಗದರ್ಶನಕ್ಕಾಗಿ ನಮ್ಮನ್ನು ಸಂಪರ್ಕಿಸಿ.
    </p>
</section>

<section id="services">
    <h2>Our Services | ನಮ್ಮ ಸೇವೆಗಳು</h2>

    <div class="service">
        <h3>1. Love and Relationship Guidance</h3>
        <p>ಪ್ರೀತಿ ಮತ್ತು ಸಂಬಂಧಗಳ ಸಮಸ್ಯೆಗಳಿಗೆ ಮಾರ್ಗದರ್ಶನ.</p>
        <p>Traditional astrology consultation for relationship concerns.</p>
    </div>

    <div class="service">
        <h3>2. Marriage Guidance</h3>
        <p>ವಿವಾಹ ಮತ್ತು ಮದುವೆ ಸಂಬಂಧಿತ ಮಾರ್ಗದರ್ಶನ.</p>
        <p>Consultation for marriage-related concerns.</p>
    </div>

    <div class="service">
        <h3>3. Job and Career Guidance</h3>
        <p>ಉದ್ಯೋಗ ಮತ್ತು ವೃತ್ತಿ ಸಂಬಂಧಿತ ಮಾರ್ಗದರ್ಶನ.</p>
        <p>Traditional astrology guidance for career concerns.</p>
    </div>

    <div class="service">
        <h3>4. Kundali Matching</h3>
        <p>ಜಾತಕ ಹೊಂದಾಣಿಕೆ.</p>
        <p>Kundali matching and traditional compatibility consultation.</p>
    </div>

    <div class="service">
        <h3>5. Horoscope Reading</h3>
        <p>ಜಾತಕ ಮತ್ತು ರಾಶಿ ಭವಿಷ್ಯ ವಿಶ್ಲೇಷಣೆ.</p>
        <p>Personal horoscope reading and astrology consultation.</p>
    </div>

    <div class="service">
        <h3>6. Family Guidance</h3>
        <p>ಕುಟುಂಬ ಸಂಬಂಧಿತ ಸಮಸ್ಯೆಗಳಿಗೆ ಮಾರ್ಗದರ್ಶನ.</p>
        <p>Traditional guidance for family-related concerns.</p>
    </div>

    <div class="service">
        <h3>7. Money and Financial Concerns</h3>
        <p>ಹಣಕಾಸು ಮತ್ತು ಆರ್ಥಿಕ ಸಮಸ್ಯೆಗಳ ಕುರಿತು ಮಾರ್ಗದರ್ಶನ.</p>
        <p>Traditional astrology consultation for financial concerns.</p>
    </div>

</section>

<section id="consultation">
    <h2>Request Consultation | ಸಮಾಲೋಚನೆಗಾಗಿ ವಿನಂತಿಸಿ</h2>

    <p>Fill in your details. Your enquiry will open in WhatsApp.</p>

    <form action="/consultation" method="POST">

        <label>Your Name</label>
        <input type="text" name="name"
               placeholder="Enter your name" required>

        <label>Your Phone Number</label>
        <input type="tel" name="phone"
               placeholder="Enter your phone number" required>

        <label>Select a Service</label>
        <select name="service" required>
            <option value="">Choose a service</option>
            <option>Love and Relationship Guidance</option>
            <option>Marriage Guidance</option>
            <option>Job and Career Guidance</option>
            <option>Kundali Matching</option>
            <option>Horoscope Reading</option>
            <option>Family Guidance</option>
            <option>Money and Financial Concerns</option>
        </select>

        <label>Your Message</label>
        <textarea name="message" rows="4"
                  placeholder="Write your enquiry"></textarea>

        <button class="button whatsapp" type="submit">
            Request Consultation on WhatsApp
        </button>

    </form>
</section>

<section id="contact">
    <h2>Contact Us | ಸಂಪರ್ಕಿಸಿ</h2>

    <h3>Pandit Santhosh Bhatt</h3>

    <p>Phone: 9901005534</p>

    <a class="button whatsapp"
       href="https://wa.me/919901005534">
       WhatsApp Us
    </a>

    <a class="button" href="tel:+919901005534">
       Call Us
    </a>
</section>

<footer>
    <p>© 2026 Sri Guru Jyothishya</p>
    <p>Traditional Astrology Consultation</p>
    <a href="/privacy">Privacy Policy</a> |
    <a href="/terms">Terms & Conditions</a>
</footer>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(STYLE)


@app.route("/consultation", methods=["POST"])
def consultation():

    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    service = request.form.get("service", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not phone or not service:
        return "Please fill in all required fields.", 400

    enquiry = (
        "Sri Guru Jyothishya - Consultation Request\n"
        f"Name: {name}\n"
        f"Phone: {phone}\n"
        f"Service: {service}\n"
        f"Message: {message}"
    )

    return redirect(WHATSAPP + "?text=" + quote(enquiry))


@app.route("/privacy")
def privacy():
    content = """
    <section>
        <h2>Privacy Policy | ಗೌಪ್ಯತಾ ನೀತಿ</h2>
        <p>We respect customer privacy.</p>
        <p>Information submitted through the consultation form
        is used to respond to enquiries.</p>
        <p>When you submit the form, WhatsApp opens with your
        enquiry details. You choose whether to send the message.</p>
        <p>Phone: 9901005534</p>
    </section>
    """
    return render_template_string(STYLE, content=content)


@app.route("/terms")
def terms():
    content = """
    <section>
        <h2>Terms & Conditions | ನಿಯಮಗಳು ಮತ್ತು ಷರತ್ತುಗಳು</h2>
        <p>Astrology consultations are provided for traditional
        and personal guidance purposes.</p>
        <p>Results are not guaranteed. Astrology guidance should
        not replace professional medical, legal or financial advice.</p>
        <p>Phone: 9901005534</p>
    </section>
    """
    return render_template_string(STYLE, content=content)


if __name__ == "__main__":
    app.run(debug=False,
use_reloader=False)
