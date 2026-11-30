from flask import Flask, render_template_string

app = Flask(__name__)

PHONE = "9901005534"
WHATSAPP = "https://wa.me/919901005534"

STYLE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<meta name="google-site-verification" content="sd0xquY7PhwEy6BBhZsSGWToDBp7_GAUCFHvxWJHaNc" />

<title>Sri Guru Jyothishya | Pandit Santhosh Bhatt</title>

<meta name="description" content="Sri Guru Jyothishya - Astrology consultation and traditional guidance by Pandit Santhosh Bhatt. Contact us for enquiries.">

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial, sans-serif;
    color: #593600;
    background:
        linear-gradient(rgba(255,244,220,0.88),
                        rgba(255,244,220,0.88)),
        url('/static/Raghavendra.jpeg');
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

header {
    background: #8b4513;
    color: white;
    text-align: center;
    padding: 25px 10px;
}

header h1 {
    margin: 8px;
}

nav {
    background: #af8700;
    padding: 14px;
    text-align: center;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 8px;
    font-weight: bold;
}

section {
    padding: 25px;
    margin: 20px 15px;
    background: rgba(255,244,220,0.95);
    border-radius: 12px;
    border: 1px solid #c49a32;
}

h2 {
    color: #8b4513;
}

.service {
    background: #fffaf0;
    border: 1px solid #d2a64a;
    border-radius: 10px;
    padding: 18px;
    margin: 12px 0;
}

.success-card {
    max-width: 700px;
    margin: 15px 0;
    padding: 22px;
    background: #fff8e7;
    border: 2px solid #af8700;
    border-radius: 12px;
    text-align: left;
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
}

.whatsapp {
    background: #218c43;
}

footer {
    background: #593600;
    color: white;
    padding: 20px;
    text-align: center;
}

footer a {
    color: #ffe5a0;
    margin: 8px;
}

@media (max-width: 600px) {
    nav a {
        display: inline-block;
        margin: 7px;
    }

    section {
        padding: 18px;
    }
}
</style>
</head>

<body>

<header>
    <h1>ಶ್ರೀ ಗುರು ರಾಘವೇಂದ್ರ ಜ್ಯೋತಿಷ್ಯ</h1>
    <h1>Sri Guru Jyothishya</h1>
    <h3>Pandit Santhosh Bhatt</h3>
</header>

<nav>
    <a href="/">Home</a>
    <a href="/#about">About Us</a>
    <a href="/#services">Services</a>
    <a href="/#success">Customer Success</a>
    <a href="/#contact">Contact</a>
</nav>

{{ content | safe }}

<footer>
    <p>© 2026 Sri Guru Jyothishya</p>
    <a href="/privacy">Privacy Policy</a>
    |
    <a href="/terms">Terms & Conditions</a>
</footer>

</body>
</html>
"""


@app.route("/")
def home():

    content = """
    <section>
        <h2>Welcome to Sri Guru Jyothishya</h2>
        <h3>ಶ್ರೀ ಗುರು ಜ್ಯೋತಿಷ್ಯ ಸೇವೆಗೆ ಸ್ವಾಗತ</h3>

        <p>
            Get astrology guidance for your concerns
            from Pandit Santhosh Bhatt.
        </p>

        <p>
            ನಿಮ್ಮ ಸಮಸ್ಯೆಗಳಿಗೆ ಪಂಡಿತ್ ಸಂತೋಷ್ ಭಟ್ ಅವರಿಂದ
            ಜ್ಯೋತಿಷ್ಯ ಮಾರ್ಗದರ್ಶನ ಪಡೆಯಿರಿ.
        </p>

        <a class="button whatsapp"
           href="https://wa.me/919901005534">
           Chat on WhatsApp
        </a>

        <a class="button"
           href="tel:+919901005534">
           Call Now
        </a>
    </section>

    <section id="about">
        <h2>About Us | ನಮ್ಮ ಬಗ್ಗೆ</h2>

        <p>
            Sri Guru Jyothishya offers astrology
            consultations and traditional guidance
            for people seeking clarity in life.
        </p>

        <p>
            ಶ್ರೀ ಗುರು ಜ್ಯೋತಿಷ್ಯದ ಮೂಲಕ ಜೀವನದ ವಿವಿಧ
            ಸಮಸ್ಯೆಗಳಿಗೆ ಸಾಂಪ್ರದಾಯಿಕ ಜ್ಯೋತಿಷ್ಯ
            ಮಾರ್ಗದರ್ಶನ ನೀಡಲಾಗುತ್ತದೆ.
        </p>

        <p>
            Our aim is to listen to your concerns
            and provide guidance with care and respect.
        </p>
    </section>

    <section id="services">
        <h2>Our Services | ನಮ್ಮ ಸೇವೆಗಳು</h2>

        <div class="service">
            <h3>Love and Marriage Guidance</h3>
            <h3>ಪ್ರೀತಿ ಮತ್ತು ವಿವಾಹ ಸಮಸ್ಯೆಗಳಿಗೆ ಮಾರ್ಗದರ್ಶನ</h3>
            <p>Guidance for relationship and marriage concerns.</p>
        </div>

        <div class="service">
            <h3>Family Guidance</h3>
            <h3>ಕುಟುಂಬ ಸಮಸ್ಯೆಗಳಿಗೆ ಮಾರ್ಗದರ್ಶನ</h3>
            <p>Consultation for family-related concerns.</p>
        </div>

        <div class="service">
            <h3>Career Guidance</h3>
            <h3>ಉದ್ಯೋಗ ಮತ್ತು ವೃತ್ತಿ ಮಾರ್ಗದರ್ಶನ</h3>
            <p>Traditional astrology guidance for career concerns.</p>
        </div>

        <div class="service">
            <h3>Astrology Consultation</h3>
            <h3>ಜ್ಯೋತಿಷ್ಯ ಸಮಾಲೋಚನೆ</h3>
            <p>Personal astrology consultation.</p>
        </div>
    </section>

    <section id="success">
        <h2>Customer Success Stories</h2>
        <h2>ಗ್ರಾಹಕರ ಸಂತೋಷದ ಅನುಭವಗಳು</h2>

        <div class="success-card">
            <h2>🙏 1 Lakh+ People Helped</h2>

            <p>
                Santosh Guruji has helped more than
                1 lakh people with their life problems
                through astrology guidance.
            </p>

            <h2>🙏 1 ಲಕ್ಷಕ್ಕೂ ಹೆಚ್ಚು ಜನರಿಗೆ ಮಾರ್ಗದರ್ಶನ</h2>

            <p>
                ಸಂತೋಷ್ ಗುರುಜಿಯವರು ಜ್ಯೋತಿಷ್ಯ
                ಮಾರ್ಗದರ್ಶನದ ಮೂಲಕ 1 ಲಕ್ಷಕ್ಕೂ ಹೆಚ್ಚು
                ಜನರಿಗೆ ಅವರ ಜೀವನದ ಸಮಸ್ಯೆಗಳಲ್ಲಿ
                ಸಹಾಯ ಮತ್ತು ಮಾರ್ಗದರ್ಶನ ನೀಡಿದ್ದಾರೆ.
            </p>
        </div>

        <div class="success-card">
            <h3>🙏 A Customer-Shared Experience</h3>
            <h3>ಗ್ರಾಹಕರು ಹಂಚಿಕೊಂಡ ಅನುಭವ</h3>

            <p>
                A customer shared their experience of a
                7-year relationship that faced difficulties
                and a 6-month separation.
            </p>

            <p>
                They shared that the relationship was
                restored, both families agreed, and their
                wedding is planned for December 2026.
            </p>

            <p>
                <strong>Thank you, Santosh Guruji!</strong>
            </p>

            <p>
                <em>Shared by a customer.</em>
            </p>
        </div>
    </section>

    <section id="contact">
        <h2>Contact Us | ಸಂಪರ್ಕಿಸಿ</h2>

        <p><strong>Pandit Santhosh Bhatt</strong></p>
        <p>Phone: 9901005534</p>
        <p>ಜ್ಯೋತಿಷ್ಯ ಸಲಹೆಗಾಗಿ ಸಂಪರ್ಕಿಸಿ.</p>

        <a class="button whatsapp"
           href="https://wa.me/919901005534">
           WhatsApp Us
        </a>

        <a class="button"
           href="tel:+919901005534">
           Call Us
        </a>
    </section>
    """

    return render_template_string(STYLE, content=content)


@app.route("/privacy")
def privacy():

    content = """
    <section>
        <h2>Privacy Policy | ಗೌಪ್ಯತಾ ನೀತಿ</h2>

        <p>
            Sri Guru Jyothishya respects the privacy
            of its visitors and customers.
        </p>

        <p>
            ಶ್ರೀ ಗುರು ಜ್ಯೋತಿಷ್ಯವು ಗ್ರಾಹಕರ ಗೌಪ್ಯತೆಯನ್ನು
            ಗೌರವಿಸುತ್ತದೆ.
        </p>

        <h3>Information We Collect</h3>
        <p>
            We may receive information such as your
            name and phone number when you contact us
            for a consultation.
        </p>

        <h3>How We Use Information</h3>
        <p>
            Information is used to respond to enquiries
            and provide requested consultation services.
        </p>

        <h3>Information Sharing</h3>
        <p>
            We do not intentionally sell personal
            information to others.
        </p>

        <h3>Contact</h3>
        <p>Phone: 9901005534</p>
    </section>
    """

    return render_template_string(STYLE, content=content)


@app.route("/terms")
def terms():

    content = """
    <section>
        <h2>Terms & Conditions | ನಿಯಮಗಳು ಮತ್ತು ಷರತ್ತುಗಳು</h2>

        <h3>Use of Services</h3>
        <p>
            By contacting Sri Guru Jyothishya,
            you agree to use our consultation services
            respectfully and lawfully.
        </p>

        <h3>Astrology Guidance</h3>
        <p>
            Astrology consultations are provided
            for personal guidance and traditional
            belief-based purposes.
        </p>

        <p>
            Results are not guaranteed. Astrology
            guidance should not replace professional
            medical, legal or financial advice.
        </p>

        <h3>Communication</h3>
        <p>
            Customers can contact us by phone or
            WhatsApp for enquiries.
        </p>

        <h3>Contact</h3>
        <p>Phone: 9901005534</p>
    </section>
    """

    return render_template_string(STYLE, content=content)


if __name__ == "__main__":
    app.run(debug=False,
use_reloader=False)
