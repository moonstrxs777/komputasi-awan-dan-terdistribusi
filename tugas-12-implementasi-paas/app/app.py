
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

        <title>FoodGo - PaaS Deployment</title>

        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}

            body {{
                font-family: Arial, sans-serif;
                background: #f3f5f9;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 25px;
                color: #333333;
            }}

            /* WHITE CARD */
            .container {{
                background: #ffffff;
                width: 100%;
                max-width: 900px;
                min-height: 500px;
                border-radius: 16px;
                padding: 65px 35px;
                display: flex;
                justify-content: center;
                align-items: center;
                text-align: center;
                box-shadow: 0 5px 20px rgba(0, 0, 0, 0.06);
            }}

            .content {{
                width: 100%;
            }}

            /* TITLE */
            h1 {{
                color: #3065d9;
                font-size: 42px;
                font-weight: 700;
                margin-bottom: 24px;
            }}

            h2 {{
                color: #111111;
                font-size: 30px;
                margin-bottom: 30px;
            }}

            /* INFORMATION */
            .info {{
                font-size: 20px;
                margin-bottom: 24px;
                color: #444444;
                line-height: 1.5;
            }}

            .info strong {{
                font-weight: 700;
            }}

            /* SUCCESS STATUS */
            .status {{
                color: #168329;
                font-size: 21px;
                font-weight: 700;
                margin: 25px 0;
            }}

            /* DESCRIPTION */
            .description {{
                font-size: 20px;
                color: #555555;
                margin-top: 25px;
                line-height: 1.5;
            }}

            /* HEALTH CHECK */
            .health-check {{
                display: inline-block;
                margin-top: 25px;
                padding: 12px 24px;
                background: #3065d9;
                color: #ffffff;
                text-decoration: none;
                border-radius: 8px;
                font-size: 15px;
                font-weight: 600;
                transition: 0.3s;
            }}

            .health-check:hover {{
                background: #1e4fb5;
                transform: translateY(-2px);
            }}

            /* RESPONSIVE */
            @media (max-width: 600px) {{
                .container {{
                    min-height: 450px;
                    padding: 45px 20px;
                }}

                h1 {{
                    font-size: 34px;
                }}

                h2 {{
                    font-size: 23px;
                }}

                .info,
                .description {{
                    font-size: 16px;
                }}

                .status {{
                    font-size: 18px;
                }}
            }}
        </style>
    </head>

    <body>

        <div class="container">

            <div class="content">

                <h1>FoodGo</h1>

                <h2>Aplikasi PaaS - Tugas 12</h2>

                <p class="info">
                    <strong>Nama Kelompok:</strong> {NAMA_KELOMPOK}
                </p>

                <p class="info">
                    <strong>Anggota:</strong> {ANGGOTA_KELOMPOK}
                </p>

                <p class="info">
                    <strong>Waktu Server:</strong> {waktu_server}
                </p>

                <p class="status">
                    Aplikasi berhasil berjalan!
                </p>

                <p class="description">
                    Platform as a Service (PaaS)
                </p>

                <p class="description">
                    Komputasi Awan - Pekan 12
                </p>

                <a href="/health" class="health-check">
                    Check Server Health →
                </a>

            </div>

        </div>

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