from flask import Flask, request, jsonify, render_template_string
import os

app = Flask(__name__)

def cargar_menu_desde_sql():
    """Función para sincronizar el ECS-01 con el ECS-03 (db.sql)"""
    menu_cargado = {}
    try:
        ruta = os.path.join(os.path.dirname(__file__), 'db.sql')
        if not os.path.exists(ruta):
            print("⚠️ ADVERTENCIA: No se encontró db.sql, usando menú de respaldo.")
            return {"1": {"nombre": "Hamburguesa (Respaldo)", "precio": 18000, "icono": "fa-hamburger"}}
            
        with open(ruta, 'r', encoding='utf-8') as f:
            for linea in f:
                linea = linea.strip()
                if linea.startswith('--') or not linea or '|' not in linea:
                    continue
                
                parts = linea.split('|')
                if len(parts) == 4:
                    id_p, nombre, precio, icono = parts
                    menu_cargado[id_p] = {
                        "nombre": nombre,
                        "precio": int(precio),
                        "icono": icono
                    }
        print(f"✅ Baseline v1.0 cargada exitosamente desde db.sql")
        return menu_cargado
    except Exception as e:
        print(f"❌ Error al leer db.sql: {e}")
        return {}

# CARGA INICIAL DE LA LÍNEA BASE
MENU = cargar_menu_desde_sql()

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>SGR - Gourmet Pro v1.0</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
</head>
<body class="bg-slate-50 min-h-screen">
    <header class="bg-slate-900 text-white p-6 shadow-2xl mb-8">
        <div class="container mx-auto flex justify-between items-center">
            <div>
                <h1 class="text-2xl font-black text-indigo-400 tracking-tighter">GOURMET PRO <span class="text-white font-light text-lg">v1.0</span></h1>
                <p class="text-[10px] text-slate-400 uppercase tracking-widest">Brayan Herrera | Helio Ruber López</p>
            </div>
            <span class="bg-indigo-600 text-[10px] font-bold px-3 py-1 rounded-full uppercase">Baseline Synchronized</span>
        </div>
    </header>

    <main class="container mx-auto px-6 grid grid-cols-1 lg:grid-cols-3 gap-10">
        <div class="lg:col-span-2">
            <h2 class="text-xl font-bold text-slate-800 mb-6 flex items-center">
                <i class="fas fa-list-ul mr-3 text-indigo-600"></i> Menú
            </h2>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                {% for id, item in menu.items() %}
                <button onclick="agregar('{{id}}')" class="bg-white p-6 rounded-2xl shadow-sm border border-slate-100 hover:border-indigo-500 hover:shadow-xl transition-all text-left active:scale-95 group">
                    <div class="flex justify-between items-center">
                        <div>
                            <div class="font-bold text-slate-800 text-lg group-hover:text-indigo-600">{{item.nombre}}</div>
                            <div class="text-indigo-600 font-black">$ {{item.precio}}</div>
                        </div>
                        <i class="fas {{item.icono}} text-3xl text-slate-100 group-hover:text-indigo-100"></i>
                    </div>
                </button>
                {% endfor %}
            </div>
        </div>

        <div class="bg-white rounded-3xl shadow-2xl p-8 border border-slate-100 h-fit sticky top-10">
            <h2 class="text-xl font-bold text-slate-800 mb-6 flex items-center border-b pb-4">
                <i class="fas fa-receipt mr-3 text-indigo-600"></i> Comanda Actual
            </h2>
            <div id="lista" class="space-y-3 mb-8 min-h-[120px]">
                <p class="text-slate-400 text-center py-10 italic">Esperando selección...</p>
            </div>
            <div class="border-t border-slate-100 pt-6">
                <div class="flex justify-between text-2xl font-black text-slate-900">
                    <span>TOTAL:</span>
                    <span id="total-txt">$ 0</span>
                </div>
                <button onclick="enviar()" class="w-full mt-8 bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-4 rounded-2xl shadow-lg transition-all">
                    CONFIRMAR VENTA V1.0
                </button>
            </div>
        </div>
    </main>

    <script>
        const MENU_JS = {{ menu | tojson }};
        let carrito = {};

        function agregar(id) {
            if (carrito[id]) { carrito[id].cant += 1; } 
            else { carrito[id] = { n: MENU_JS[id].nombre, p: MENU_JS[id].precio, cant: 1 }; }
            dibujar();
        }

        function quitar(id) {
            if (carrito[id].cant > 1) { carrito[id].cant -= 1; } 
            else { delete carrito[id]; }
            dibujar();
        }

        function dibujar() {
            const l = document.getElementById('lista');
            const ids = Object.keys(carrito);
            if (!ids.length) { 
                l.innerHTML = '<p class="text-slate-400 text-center py-10 italic">Esperando selección...</p>';
                document.getElementById('total-txt').innerText = '$ 0';
                return; 
            }
            l.innerHTML = '';
            let total = 0;
            ids.forEach(id => {
                const i = carrito[id];
                const sub = i.p * i.cant;
                total += sub;
                l.innerHTML += `
                    <div class="flex justify-between items-center bg-slate-50 p-3 rounded-xl border border-slate-100">
                        <div><b class="text-sm">${i.n}</b><br><small class="text-indigo-600">x${i.cant} - $${sub}</small></div>
                        <button onclick="quitar('${id}')" class="text-red-400 hover:text-red-600"><i class="fas fa-minus-circle"></i></button>
                    </div>`;
            });
            document.getElementById('total-txt').innerText = '$ ' + total;
        }

        async function enviar() {
            const ids = Object.keys(carrito);
            if(!ids.length) return alert("Carrito vacío");
            
            let dataEnvio = [];
            ids.forEach(id => { for(let i=0; i<carrito[id].cant; i++) dataEnvio.push(id); });

            const res = await fetch('/procesar', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({ p: dataEnvio })
            });
            const d = await res.json();
            alert("✅ Venta Exitosa\\nTotal: $" + d.t);
            carrito = {}; dibujar();
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE, menu=MENU)

@app.route('/procesar', methods=['POST'])
def procesar():
    datos = request.get_json()
    ids = datos.get('p', [])
    total = sum(MENU[i]['precio'] for i in ids if i in MENU)
    print(f"\n[AUDITORÍA] Venta Baseline v1.0 procesada: ${total}")
    return jsonify({"status": "ok", "t": total})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)