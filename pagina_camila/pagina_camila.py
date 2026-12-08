from flask import Flask, render_template_string

app = Flask(__name__)

pagina = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Para Camila </title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            padding: 20px;
            min-height: 100vh;
            font-family: Arial, sans-serif;
            background: linear-gradient(123deg, #ff9a9e, #ffe0ec);
            display: flex;
            justify-content: center;
            align-items: center;
            text-align: center;
        }

        .container {
            background: white;
            padding: 35px 25px;
            border-radius: 25px;
            width: 100%;
            max-width: 500px;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
        }

        h1 {
            color: #e75480;
            font-size: 32px;
            margin: 12px 0;
        }

        p {
            color: #777;
            font-size: 17px;
            line-height: 1.6;
        }

        button {
            background: #ff69a6;
            color: white;
            border: none;
            padding: 15px 25px;
            border-radius: 30px;
            cursor: pointer;
            font-size: 16px;
            transition: background 0.3s, transform 0.3s;
            touch-action: manipulation;
        }

        button:hover {
            background: #e84383;
            transform: scale(1.05);
        }

        button:focus-visible {
            outline: 3px solid #9b2855;
            outline-offset: 4px;
        }

        .mensaje {
            color: #e75480;
            font-size: 19px;
            font-weight: bold;
            line-height: 1.5;
            margin-top: 25px;
            min-height: 55px;
        }

        .corazon {
            font-size: 45px;
            margin: 10px;
        }

        @media (max-width: 480px) {
            .container {
                padding: 28px 18px;
            }

            h1 {
                font-size: 27px;
            }

            p {
                font-size: 16px;
            }

            .mensaje {
                font-size: 18px;
            }
        }
    </style>
</head>

<body>
    <main class="container">
        <div class="corazon">💖</div>

        <h1>Para Camila</h1>

        <p>
            Hice esta pequeña página para ti con lo que sé de programación.
            No es mucho ni muy wow, pero espero que te guste. Sé que no has
            estado muy bien últimamente y que has tenido problemas que no les
            cuentas a los demás. Quiero decirte que eres una niña muy fuerte,
            que puedes con todo. Te admiro muchísimo y nunca dejes de ser tú.
            Te quiero. <3
        </p>

        <button type="button" onclick="mostrarMensaje()">
            Púchale acá :v
        </button>

        <div class="mensaje" id="mensaje" aria-live="polite">
            picale varias veces
        </div>
    </main>

    <script>
        const mensajes = [
            "Camila, nunca olvides lo especial que eres para mí y para todos tus amigos. ",
            "Extraño mucho cómo éramos antes y créeme que esa parte me hace falta. ",
            "Nunca dudes de ti ni de lo que eres capaz. Eres una niña muy fuerte y valiente. ",
            "Eres el six de mi seven. "
        ];

        function mostrarMensaje() {
            const elementoMensaje = document.getElementById("mensaje");
            const aleatorio = Math.floor(Math.random() * mensajes.length);
            elementoMensaje.textContent = mensajes[aleatorio];
        }
    </script>
</body>
</html>
"""

@app.route("/")
def inicio():
    return render_template_string(pagina)

if __name__ == "__main__":
    # Permite abrir la página desde otros dispositivos conectados
    # a la misma red Wi-Fi usando la dirección IP de esta computadora.
    app.run(host="0.0.0.0", port=5000, debug=False)
