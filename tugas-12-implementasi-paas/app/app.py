"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

NAMA_KELOMPOK = "awan"


@app.route("/")
def index():
    #TODO 1: kembalikan response yang menampilkan NAMA_KELOMPOK dan
    # waktu server saat ini (datetime.datetime.now()).
    waktu_server = datetime.datetime.now().astimezone().isoformat(
        timespec="seconds"
    )

    return f"""
        <!DOCTYPE html>
        <html lang="id">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>FoodGo - Traditional Food Delivery</title>

            <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">

            <style>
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

                /* NAVBAR */
                header {{
                    width: 100%;
                    padding: 20px 8%;
                    display: flex;
                    align-items: center;
                    justify-content: space-between;
                    background: #f7efe1;
                    position: sticky;
                    top: 0;
                    z-index: 100;
                }}

                .logo {{
                    font-size: 27px;
                    font-weight: 800;
                    color: #f15a24;
                    text-decoration: none;
                }}

                .logo span {{
                    color: #30231d;
                }}

                nav {{
                    display: flex;
                    align-items: center;
                    gap: 25px;
                }}

                nav a {{
                    color: #30231d;
                    text-decoration: none;
                    font-size: 12px;
                    font-weight: 600;
                    transition: .3s;
                }}

                nav a:hover {{
                    color: #f15a24;
                }}

                .order-btn {{
                    background: #f15a24;
                    color: white;
                    padding: 10px 22px;
                    border-radius: 25px;
                }}

                /* HERO */
                .hero {{
                    min-height: 530px;
                    padding: 65px 10%;
                    display: flex;
                    align-items: center;
                    justify-content: space-between;
                    gap: 40px;
                    overflow: hidden;
                    position: relative;
                }}

                .hero-text {{
                    flex: 1;
                    z-index: 2;
                }}

                .hero-text .subtitle {{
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

                .hero-text p {{
                    max-width: 450px;
                    font-size: 14px;
                    line-height: 1.9;
                    color: #766c63;
                    margin-bottom: 30px;
                }}

                .primary-btn {{
                    display: inline-block;
                    background: #ef5b25;
                    color: white;
                    text-decoration: none;
                    padding: 13px 28px;
                    border-radius: 30px;
                    font-size: 13px;
                    font-weight: 600;
                    transition: .3s;
                }}

                .primary-btn:hover {{
                    background: #c94316;
                    transform: translateY(-3px);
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

                /* ABOUT US */
                .about {{
                    background: #ffffff;
                    padding: 85px 10%;
                    display: flex;
                    align-items: center;
                    justify-content: space-between;
                    gap: 70px;
                }}

                .about-images {{
                    flex: 1;
                    display: flex;
                    align-items: center;
                    gap: 15px;
                }}

                .about-images img {{
                    width: 50%;
                    height: 270px;
                    object-fit: cover;
                    border-radius: 8px;
                    box-shadow: 0 8px 20px #00000010;
                }}

                .about-images img:nth-child(2) {{
                    margin-top: 55px;
                }}

                .about-text {{
                    flex: 1;
                }}

                .about-text .subtitle {{
                    color: #ef5b25;
                    font-size: 12px;
                    font-weight: 700;
                    letter-spacing: 3px;
                    margin-bottom: 15px;
                }}

                .about-text h2 {{
                    font-size: 35px;
                    margin-bottom: 20px;
                }}

                .about-text p {{
                    font-size: 13px;
                    line-height: 2;
                    color: #888078;
                    margin-bottom: 25px;
                }}

                /* SERVICES */
                .services {{
                    padding: 65px 10%;
                    background: #f7efe1;
                    display: grid;
                    grid-template-columns: repeat(4, 1fr);
                    gap: 25px;
                    text-align: center;
                }}

                .service-item {{
                    padding: 15px;
                }}

                .service-icon {{
                    width: 75px;
                    height: 75px;
                    margin: auto auto 15px;
                    border-radius: 50%;
                    background: #ffffff;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    font-size: 35px;
                    box-shadow: 0 5px 20px #00000008;
                }}

                .service-item h3 {{
                    font-size: 14px;
                    margin-bottom: 8px;
                }}

                .service-item p {{
                    font-size: 11px;
                    line-height: 1.7;
                    color: #887c71;
                }}

                /* FOOTER - DIPERTAHANKAN */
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

                .footer-column p,
                .footer-column a {{
                    display: block;
                    color: #c6b8ad;
                    font-size: 14px;
                    margin-bottom: 14px;
                    line-height: 1.6;
                    text-decoration: none;
                }}

                .footer-column a:hover {{
                    color: #f97316;
                }}
                
                
                .health-check {{
                    display: inline-flex !important;
                    align-items: center;
                    gap: 9px;
                    width: fit-content;
                    background: #f97316;
                    color: #ffffff !important;
                    padding: 11px 19px;
                    border-radius: 8px;
                    font-size: 13px !important;
                    font-weight: 600;
                    margin-top: 8px;
                    transition: 0.3s;
                }}

                .health-check:hover {{
                    background: #ea580c;
                    color: #ffffff !important;
                    transform: translateY(-2px);
                    box-shadow: 0 5px 15px #f9731640;
                }}


                .footer-column strong {{
                    color: #fffaf3;
                }}

                .server-status {{
                    color: #86efac !important;
                }}

                .footer-bottom {{
                    border-top: 1px solid #49382f;
                    padding-top: 22px;
                    color: #a99a8e;
                    font-size: 13px;
                    line-height: 1.8;
                }}

                /* RESPONSIVE */
                @media (max-width: 900px) {{
                    header {{
                        padding: 18px 5%;
                    }}

                    nav {{
                        gap: 12px;
                    }}

                    nav a {{
                        font-size: 10px;
                    }}

                    .hero,
                    .about {{
                        padding-left: 6%;
                        padding-right: 6%;
                    }}
                }}

                @media (max-width: 650px) {{
                    header {{
                        flex-wrap: wrap;
                        gap: 15px;
                    }}

                    nav {{
                        flex-wrap: wrap;
                        gap: 12px;
                    }}

                    .hero {{
                        flex-direction: column;
                        text-align: center;
                        padding-top: 55px;
                    }}

                    .hero-text p {{
                        margin-left: auto;
                        margin-right: auto;
                    }}

                    .hero-image {{
                        width: 100%;
                        height: 290px;
                    }}

                    .hero-image img {{
                        height: 260px;
                        width: 260px;
                    }}

                    .hero-image::before {{
                        width: 300px;
                        height: 300px;
                        right: -100px;
                    }}

                    .about {{
                        flex-direction: column;
                        gap: 50px;
                    }}

                    .about-images {{
                        width: 100%;
                    }}

                    .about-images img {{
                        height: 200px;
                    }}

                    .about-text {{
                        text-align: center;
                    }}

                    .services {{
                        grid-template-columns: repeat(2, 1fr);
                        padding: 45px 5%;
                    }}

                    .footer-container {{
                        grid-template-columns: 1fr;
                        gap: 30px;
                    }}

                    footer {{
                        padding: 40px 6% 20px;
                    }}
                }}
            </style>
        </head>

        <body>

            <!-- NAVBAR -->
            <header>
                <a href="/" class="logo">Food<span>Go.</span></a>

                <nav>
                    <a href="#home">Home</a>
                    <a href="#about">Menu</a>
                    <a href="#contact">Contact Us</a>
                    <a href="#contact" class="order-btn">Order</a>
                </nav>
            </header>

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

            <!-- ABOUT US -->
            <section class="about" id="about">

                <div class="about-images">
                    <img
                        src="https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=600"
                        alt="Traditional food"
                    >

                    <img
                        src="https://images.unsplash.com/photo-1490645935967-10de6ba17061?w=600"
                        alt="Fresh food ingredients"
                    >
                </div>

                <div class="about-text">
                    <div class="subtitle">GET TO KNOW US</div>

                    <h2>ABOUT US</h2>

                    <p>
                        Delicious Food, Delivered Fast.
                    </p>

                    <a href="#services" class="primary-btn">
                        Explore More →
                    </a>
                </div>

            </section>

            <footer id="contact">
                <div class="footer-container">

                    <div class="footer-brand">
                        <h2>Food<span>Go.</span></h2>
                        <p>
                            Delicious Food, Delivered Fast.
                        </p>
                    </div>

                    <div class="footer-column">
                        <h3>INFORMASI KELOMPOK</h3>

                        <p>
                            Nama Kelompok:
                            <strong>{NAMA_KELOMPOK}</strong>
                        </p>

                        <p>
                            Anggota:
                            <strong>Nadia - Auliya - Sniper </strong>
                        </p>
                    </div>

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

                <div class="footer-bottom">
                    © 2026 FoodGo. All Rights Reserved.
                    <br>
                    Platform as a Service (PaaS)
                </div>
            </footer>

        </body>
        </html>
        """

@app.route("/health")
def health():
    # TODO 2: kembalikan JSON status sehat, mis. {"status": "ok", "timestamp": ...}
    waktu_server = datetime.datetime.now().astimezone().isoformat(
        timespec="seconds"
    )
    return jsonify({
        "status": "ok", "timestamp": waktu_server
    })


if __name__ == "__main__":
    # Platform PaaS umumnya menyediakan PORT lewat environment variable.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)