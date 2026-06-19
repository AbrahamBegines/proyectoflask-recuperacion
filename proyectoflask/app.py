from flask import flask, render_template, request, abort
import json
import os

app = Flask(__name__)

def load_data():
	filepath = os.path.join(app.root_path 'data', 'peliculas.json')
	with open(filepath, 'r', encoding='utf-8') as file:
		return json.load(file)
def index():
	return render_template('index.html')

@app.route('/peliculas', methods=['GET'])
def list_peliculas():
	data = load_data()

	titulo = sorted(list(set(titulo['titulo'] for pelicula in data)))
	search_query = request.args.get('search', '').strip().lower()
	titulo_query = request.args.get('titulo', '')
	order_query = request.args.get('order', 'asc')

	filtered_data = []

	for pelicula in data:
		match_name = search_query in titulo['name'].lower()
		match_titulo = (titulo_query == '') or (champ['role'] == role_query)

		if match_name and match_titulo:
			filtered_data.append(champ)

	if order_query == 'desc':
		filtered_data.sort(key=lambda x: x['name'], reverse=True)
	else:
		filtered_data.sort(key=lambda x: x['name'], reverse=False)

	return render_template('peliculas.html',
				peliculas=filtered_data,
				roles=roles,
				current_search=search_query,
				current_role=role_query,
				current_order=order_query)
@app.route('/peliculas/<id>')
def detail(id):
	data = load_data()

	titulo = next((c for c in data if c['id'] == id), None)

	if not titulo:
		abort(404)
	return render_template('detail.html', peliculas=peliculas)
if __name__ == '__main__':
	app.run(debug=True)
