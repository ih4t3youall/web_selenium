from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

@app.route('/api/submit-contact', methods=['POST'])
def submit_contact():
    data = request.get_json()
    
    # Validación simple
    errors = []
    
    if not data.get('nombre'):
        errors.append('El nombre es requerido')
    if not data.get('email'):
        errors.append('El email es requerido')
    if not data.get('edad'):
        errors.append('La edad es requerida')
    if not data.get('telefono'):
        errors.append('El teléfono es requerido')
    if not data.get('mensaje'):
        errors.append('El mensaje es requerido')
    
    if errors:
        return jsonify({'success': False, 'errors': errors}), 400
    
    # Si todo está bien
    return jsonify({
        'success': True,
        'message': 'Formulario enviado correctamente',
        'data': data
    }), 200

if __name__ == '__main__':
    app.run(debug=True, port=8083)
