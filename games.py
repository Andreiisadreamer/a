import streamlit as st
import streamlit.components.v1 as components

st.title("SNAKE")
st.subheader("FACUT INTR-O ORA)")

name = st.text_input("Enter your name:")

# Folosim un state ca să știm dacă jocul a pornit sau nu
if "game_started" not in st.session_state:
    st.session_state.game_started = False

if st.button("Start Game"):
    if name:
        st.session_state.game_started = True
    else:
        st.warning("Te rog introdu-ți numele înainte de a începe!")

if st.session_state.game_started:
    st.write(f"Welcome to the Snake Game, **{name}**!")
    st.write("Folosește săgețile de la tastatură pentru a controla șarpele.")
    
    # Codul HTML/JavaScript pentru tabelul (grid-ul) jocului
    snake_game_html = """
    <div style="display: flex; flex-direction: column; align-items: center; font-family: sans-serif;">
        <div style="font-size: 20px; margin-bottom: 10px; color: #fff;">Scor: <span id="score">0</span></div>
        <canvas id="snakeCanvas" width="400" height="400" style="border: 4px solid #4CAF50; background-color: #111; box-shadow: 0 4px 8px rgba(0,0,0,0.5);"></canvas>
    </div>

    <script>
        const canvas = document.getElementById("snakeCanvas");
        const ctx = canvas.getContext("2d");
        const scoreElement = document.getElementById("score");

        const box = 20; // Dimensiunea unei celule din tabel (20x20 pixeli)
        let score = 0;

        // Șarpele pornește din mijloc
        let snake = [{x: 10 * box, y: 10 * box}];

        // Mâncarea generată aleatoriu pe grilă
        let food = {
            x: Math.floor(Math.random() * 20) * box,
            y: Math.floor(Math.random() * 20) * box
        };

        let d = "RIGHT"; // Direcția inițială

        // Ascultăm tastele
        document.addEventListener("keydown", direction);
        function direction(event) {
            if(event.keyCode == 37 && d != "RIGHT") d = "LEFT";
            else if(event.keyCode == 38 && d != "DOWN") d = "UP";
            else if(event.keyCode == 39 && d != "LEFT") d = "RIGHT";
            else if(event.keyCode == 40 && d != "UP") d = "DOWN";
        }

        // Verificăm dacă șarpele s-a lovit de el însuși
        function collision(head, array) {
            for(let i = 0; i < array.length; i++) {
                if(head.x == array[i].x && head.y == array[i].y) return true;
            }
            return false;
        }

        // Funcția principală care desenează tabelul și actualizează jocul
        function draw() {
            // 1. Curățăm ecranul / Desenăm tabelul negru
            ctx.fillStyle = "#1e1e1e";
            ctx.fillRect(0, 0, canvas.width, canvas.height);

            // Opțional: desenăm liniile gri pentru rețea (grilă/tabel)
            ctx.strokeStyle = "#2d2d2d";
            for(let i=0; i<canvas.width; i+=box) {
                ctx.beginPath(); ctx.moveTo(i, 0); ctx.lineTo(i, canvas.height); ctx.stroke();
                ctx.beginPath(); ctx.moveTo(0, i); ctx.lineTo(canvas.width, i); ctx.stroke();
            }

            // 2. Desenăm șarpele pe tabel
            for(let i = 0; i < snake.length; i++) {
                ctx.fillStyle = (i == 0) ? "#4CAF50" : "#81C784"; // Capul verde închis, corpul verde deschis
                ctx.fillRect(snake[i].x, snake[i].y, box, box);
                ctx.strokeStyle = "#111";
                ctx.strokeRect(snake[i].x, snake[i].y, box, box);
            }

            // 3. Desenăm mâncarea
            ctx.fillStyle = "#FF5722"; // Roșu/Portocaliu
            ctx.fillRect(food.x, food.y, box, box);

            // Poziția capului actual
            let snakeX = snake[0].x;
            let snakeY = snake[0].y;

            // Direcția de mișcare
            if(d == "LEFT") snakeX -= box;
            if(d == "UP") snakeY -= box;
            if(d == "RIGHT") snakeX += box;
            if(d == "DOWN") snakeY += box;

            // Dacă șarpele mănâncă hrana
            if(snakeX == food.x && snakeY == food.y) {
                score++;
                scoreElement.innerText = score;
                food = {
                    x: Math.floor(Math.random() * 20) * box,
                    y: Math.floor(Math.random() * 20) * box
                }
            } else {
                // Scoatem coada (se mișcă înainte)
                snake.pop();
            }

            // Adăugăm noul cap în față
            let newHead = { x: snakeX, y: snakeY };

            // Verificare Game Over (perdele sau auto-coliziune)
            if(snakeX < 0 || snakeX >= canvas.width || snakeY < 0 || snakeY >= canvas.height || collision(newHead, snake)) {
                clearInterval(game);
                ctx.fillStyle = "rgba(0,0,0,0.7)";
                ctx.fillRect(0, 0, canvas.width, canvas.height);
                ctx.fillStyle = "white";
                ctx.font = "30px sans-serif";
                ctx.fillText("GAME OVER", 110, 200);
                return;
            }

            snake.unshift(newHead);
        }

        // Pornim bucla jocului (se rulează la fiecare 100ms)
        let game = setInterval(draw, 100);
    </script>
    """
    
    # Randerăm componenta HTML în Streamlit cu o înălțime suficientă
    components.html(snake_game_html, height=500)