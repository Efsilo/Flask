from flask import Flask, request, jsonify
from datetime import datetime
from uuid import uuid4
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Разрешаем все CORS запросы

# Хранилище объявлений
ads_storage = {}


def find_ad_by_id(ad_id):
    return ads_storage.get(ad_id)


@app.route('/ads', methods=['POST', 'OPTIONS'])
def create_ad():
    if request.method == 'OPTIONS':
        return '', 200

    data = request.get_json()

    if not data or 'title' not in data or 'description' not in data or 'owner' not in data:
        return jsonify({"error": "Поля 'title', 'description' и 'owner' обязательны"}), 400

    ad_id = str(uuid4())
    new_ad = {
        "id": ad_id,
        "title": data['title'],
        "description": data['description'],
        "created_at": datetime.now().isoformat(),
        "owner": data['owner']
    }

    ads_storage[ad_id] = new_ad
    return jsonify(new_ad), 201


@app.route('/ads/<ad_id>', methods=['GET'])
def get_ad(ad_id):
    ad = find_ad_by_id(ad_id)
    if not ad:
        return jsonify({"error": "Объявление не найдено"}), 404
    return jsonify(ad), 200


@app.route('/ads', methods=['GET'])
def get_all_ads():
    all_ads = list(ads_storage.values())
    all_ads.sort(key=lambda x: x['created_at'], reverse=True)
    return jsonify(all_ads), 200


@app.route('/ads/<ad_id>', methods=['PUT'])
def update_ad(ad_id):
    ad = find_ad_by_id(ad_id)
    if not ad:
        return jsonify({"error": "Объявление не найдено"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "Нет данных для обновления"}), 400

    if 'title' in data:
        ad['title'] = data['title']
    if 'description' in data:
        ad['description'] = data['description']
    if 'owner' in data:
        ad['owner'] = data['owner']

    return jsonify(ad), 200


@app.route('/ads/<ad_id>', methods=['DELETE'])
def delete_ad(ad_id):
    ad = find_ad_by_id(ad_id)
    if not ad:
        return jsonify({"error": "Объявление не найдено"}), 404

    del ads_storage[ad_id]
    return jsonify({"message": "Объявление успешно удалено"}), 200


@app.route('/')
def index():
    # ... (весь HTML код из предыдущего сообщения, который я давал)
    pass


if __name__ == '__main__':
    app.run(debug=True, port=5000)