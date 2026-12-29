
"""
Tugas 12 - FoodGo
Implementasi Platform as a Service (PaaS)
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

# Informasi kelompok
NAMA_KELOMPOK = "awan"
ANGGOTA_KELOMPOK = "Nadia - Auliya - Sniper"


@app.route("/")
def index():
    # Mengambil waktu server saat halaman diakses
    waktu_server = datetime.datetime.now().astimezone().isoformat(
        timespec="seconds"
    )

    return f"""
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <meta name="description"
              content="FoodGo - Traditional Food Delivery">

        <title>FoodGo - Traditional Food Delivery</title>

        <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap"
              rel="stylesheet">

        <style>
            /* GLOBAL */
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
                scroll-behavior: smooth;
            }}

            body {{
                font-family: 'Poppins', sans-serif;
                color: #29231f;
                background: #f7efe1;
            }}

            /* HERO SECTION */
            .hero {{
                min-height: 530px;
                padding: 65px 10%;
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 40px;
                overflow: hidden;
            }}

            .hero-text {{
                flex: 1;
            }}

            .subtitle {{
                color: #e76b32;
                font-size: 13px;
                font-weight: 600;
                letter-spacing: 2px;
                margin-bottom: 20px;
            }}

            .hero-text h1 {{
                font-size: clamp(35px, 4vw, 53px);
                line-height: 1.25;
                font-weight: 700;
                margin-bottom: 20px;
            }}

            .hero-text h1 span {{
                color: #ef5b25;
            }}

            .hero-image {{
                flex: 1;
                min-width: 0;
                height: 370px;
                display: flex;
                justify-content: center;
                align-items: center;
                position: relative;
            }}

            .hero-image::before {{
                content: "";
                position: absolute;
                width: 430px;
                height: 430px;
                background: #ef4d17;
                border-radius: 50%;
                right: -170px;
                z-index: 0;
            }}

            .hero-image img {{
                position: relative;
                z-index: 1;
                width: min(340px, 90%);
                height: 340px;
                object-fit: cover;
                border-radius: 50%;
                border: 8px solid #f7efe1;
                box-shadow: 0 15px 35px #00000020;
            }}

            /* FOOTER */
            footer {{
                background: #241813;
                color: #d6c7b8;
                padding: 55px 8% 20px;
            }}

            .footer-container {{
                max-width: 1450px;
                margin: auto;
                display: grid;
                grid-template-columns: 1.5fr 1fr 1fr;
                gap: 60px;
                padding-bottom: 55px;
            }}

            .footer-brand h2 {{
                color: #fffaf3;
                font-size: 27px;
                margin-bottom: 15px;
            }}

            .footer-brand h2 span {{
                color: #f97316;
            }}

            .footer-brand p {{
                color: #b8a99d;
                font-size: 14px;
                line-height: 1.8;
                max-width: 350px;
            }}

            .footer-column h3 {{
                color: #f5c58e;
                font-size: 14px;
                letter-spacing: 1px;
                margin-bottom: 22px;
            }}

            .footer-column p {{
                color: #c6b8ad;
                font-size: 14px;
                margin-bottom: 14px;
                line-height: 1.6;
            }}

            .footer-column strong {{
                color: #fffaf3;
            }}

            /* HEALTH CHECK BUTTON */
            .health-check {{
                display: inline-flex;
                align-items: center;
                justify-content: center;
                gap: 9px;
                width: fit-content;
                background: #f97316;
                color: #ffffff;
                padding: 11px 19px;
                border-radius: 8px;
                font-size: 13px;
                font-weight: 600;
                text-decoration: none;
                margin-top: 8px;
                transition: 0.3s;
            }}

            .health-check:hover {{
                background: #ea580c;
                color: #ffffff;
                transform: translateY(-2px);
                box-shadow: 0 5px 15px #f9731640;
            }}

            /* FOOTER COPYRIGHT */
            .footer-bottom {{
                border-top: 1px solid #49382f;
                padding-top: 22px;
                color: #a99a8e;
                font-size: 13px;
                line-height: 1.8;
            }}

            /* RESPONSIVE DESIGN */
            @media (max-width: 900px) {{
                .hero {{
                    padding-left: 6%;
                    padding-right: 6%;
                }}

                .footer-container {{
                    gap: 30px;
                }}
            }}

            @media (max-width: 650px) {{
                .hero {{
                    flex-direction: column;
                    text-align: center;
                    padding: 55px 6%;
                }}

                .hero-image {{
                    width: 100%;
                    height: 290px;
                }}

                .hero-image img {{
                    width: 260px;
                    height: 260px;
                }}

                .hero-image::before {{
                    width: 300px;
                    height: 300px;
                    right: -100px;
                }}

                .footer-container {{
                    grid-template-columns: 1fr;
                    gap: 30px;
                    padding-bottom: 35px;
                }}

                footer {{
                    padding: 40px 6% 20px;
                }}
            }}
        </style>
    </head>

    <body>

        <!-- HERO SECTION -->
        <section class="hero" id="home">

            <div class="hero-text">

                <div class="subtitle">
                    WELCOME TO FOODGO
                </div>

                <h1>
                    The Delicacy of<br>
                    Tradition in Every<br>
                    <span>Bite.</span>
                </h1>

            </div>

            <div class="hero-image">

                <img
                    src="https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=800"
                    alt="Fresh and delicious food"
                >

            </div>

        </section>

        <!-- FOOTER -->
        <footer id="contact">

            <div class="footer-container">

                <!-- FOODGO INFORMATION -->
                <div class="footer-brand">

                    <h2>Food<span>Go.</span></h2>

                    <p>
                        Delicious Food, Delivered Fast.
                    </p>

                </div>

                <!-- GROUP INFORMATION -->
                <div class="footer-column">

                    <h3>INFORMASI KELOMPOK</h3>

                    <p>
                        Nama Kelompok:
                        <strong>{NAMA_KELOMPOK}</strong>
                    </p>

                    <p>
                        Anggota:
                        <strong>{ANGGOTA_KELOMPOK}</strong>
                    </p>

                </div>

                <!-- SERVER INFORMATION -->
                <div class="footer-column">

                    <h3>SERVER INFORMATION</h3>

                    <p>
                        Waktu Server:
                        <strong>{waktu_server}</strong>
                    </p>

                    <a href="/health" class="health-check">
                        <span>●</span>
                        Check Server Health →
                    </a>

                </div>

            </div>

            <!-- COPYRIGHT -->
            <div class="footer-bottom">
                2026 FoodGo
            </div>

        </footer>

    </body>
    </html>
    """


# HEALTH CHECK ENDPOINT
@app.route("/health")
def health():

    waktu_server = datetime.datetime.now().astimezone().isoformat(
        timespec="seconds"
    )

    return jsonify({
        "status": "ok",
        "timestamp": waktu_server
    })


if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(host="0.0.0.0", port=port)