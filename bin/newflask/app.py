from flask import Flask, render_template, url_for, session, request, redirect, flash
import uuid
import datetime

app = Flask(__name__)
app.secret_key = 'a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6'

# Данные о коллекциях и наборах
collections = [
    {"id": 1, "name": "City", "description": "Городские улицы, транспорт и здания.", "image": "city_collection.jpg"},
    {"id": 2, "name": "Star Wars", "description": "Галактические сражения легенд.", "image": "starwars_collection.jpg"},
    {"id": 3, "name": "Ninjago", "description": "Мир ниндзя и древних тайн.", "image": "ninjago_collection.jpg"},
    {"id": 4, "name": "Marvel", "description": "Супергерои и эпические битвы вселенной Marvel.", "image": "marvel_collection.jpg"},
    {"id": 5, "name": "Harry Potter", "description": "Волшебный мир Хогвартса и его обитателей.", "image": "hp_collection.jpg"},
    {"id": 6, "name": "Jurassic World", "description": "Доисторические динозавры и приключения.", "image": "jurassic_world_collection.jpg"},
    {"id": 7, "name": "Technic", "description": "Сложные механизмы и мощные машины с продвинутой инженерией.", "image": "technic_collection.jpg"},
    {"id": 8, "name": "Friends", "description": "Яркие истории и повседневные приключения в городе Heartlake City.", "image": "friends_collection.jpg"},
    {"id": 9, "name": "Creator", "description": "Универсальные наборы для творчества: от зданий до техники.", "image": "creator_collection.jpg"},
    {"id": 10, "name": "Duplo", "description": "Крупные детали для малышей: безопасно и увлекательно.", "image": "duplo_collection.jpg"},
    {"id": 11, "name": "Minecraft", "description": "Приключения в пиксельном мире: криперы, алмазы и крепости.", "image": "minecraft_collection.jpg"},
    {"id": 12, "name": "Картины", "description": "Уникальные LEGO-картины для декора: от классики до поп-культуры.", "image": "art_collection.jpg"},
    {"id": 13, "name": "Властелин колец", "description": "Приключения в Средиземье: от Шира до Мордора и много всего.","image": "lotr_collection.jpg"},
    {"id": 14, "name": "LEGO Fortnite", "description": "Динамичные сражения и приключения в мире Fortnite.","image": "fortnite_collection.jpg"},
    {"id": 15, "name": "Дисней", "description": "Волшебные миры Disney: принцессы, герои и классические персонажи.","image": "disney_collection.jpg"},
    {"id": 16, "name": "DC", "description": "Будет позже.","image": "dc.jpg"},
    {"id": 17, "name": "Super Mario", "description": "Будет позже.","image": "mario.jpg"},
    {"id": 18, "name": "One-Piece", "description": "Будет позже.","image": "anime.jpg"}
]


sets = [
    # City
    {"id": 1, "name": "Полицейский участок", "price": 3499, "collection_id": 1, "image": "set1.jpg"},
    {"id": 2, "name": "Пожарная станция", "price": 3499, "collection_id": 1, "image": "set2.jpg"},
    {"id": 3, "name": "Городская улица с кафе", "price": 4499, "collection_id": 1, "image": "set3.jpg"},
    # Star Wars
    {"id": 4, "name": "Имперский шаттл", "price": 4499, "collection_id": 2, "image": "set4.jpg"},
    {"id": 5, "name": "Звезда Смерти", "price": 19999, "collection_id": 2, "image": "set5.jpg"},
    {"id": 6, "name": "Боевой истребитель X-wing", "price": 3999, "collection_id": 2, "image": "set6.jpg"},
    # Ninjago
    {"id": 7, "name": "Храм стихий", "price": 2999, "collection_id": 3, "image": "set7.jpg"},
    {"id": 8, "name": "Логово Змеиного короля", "price": 3499, "collection_id": 3, "image": "set8.jpg"},
    {"id": 9, "name": "Летающий корабль ниндзя", "price": 5499, "collection_id": 3, "image": "set9.jpg"},
    # Marvel
    {"id": 10, "name": "Мстители: Башня Мстителей", "price": 6999, "collection_id": 4, "image": "marvel1.jpg"},
    {"id": 11, "name": "Человек-паук: Дэили Бьюгл", "price": 5999, "collection_id": 4, "image": "marvel2.jpg"},
    {"id": 12, "name": "Стражи Галактики: Милано", "price": 7999, "collection_id": 4, "image": "marvel3.jpg"},
    # Harry Potter
    {"id": 13, "name": "Хогвартс: Большой зал", "price": 7999, "collection_id": 5, "image": "hp1.jpg"},
    {"id": 14, "name": "Запретный лес: Встреча с фестралами", "price": 2499, "collection_id": 5, "image": "hp2.jpg"},
    {"id": 15, "name": "Платформа 9¾", "price": 4499, "collection_id": 5, "image": "hp3.jpg"},
    {"id": 16, "name": "Комната Требований", "price": 6999, "collection_id": 5, "image": "hp4.jpg"},
    # Jurassic World
    {"id": 17, "name": "Семья Велоцирапторов", "price": 2299, "collection_id": 6,"image": "jurassic1.jpg"},
    {"id": 18, "name": "Атака тираннозавра", "price": 4499, "collection_id": 6, "image": "jurassic2.jpg"},
    {"id": 19, "name": "Индоминус Рекс на охоте", "price": 4999, "collection_id": 6, "image": "jurassic3.jpg"},
    # Technic
    {"id": 20, "name": "Гоночный болид F1", "price": 5999, "collection_id": 7, "image": "technic1.jpg"},
    {"id": 21, "name": "Экскаватор", "price": 7499, "collection_id": 7, "image": "technic2.jpg"},
    # Friends
    {"id": 22, "name": "Салон красоты в Heartlake City", "price": 2499, "collection_id": 8, "image": "friends1.jpg"},
    {"id": 23, "name": "Кафе на берегу озера", "price": 2999, "collection_id": 8, "image": "friends2.jpg"},
    # Creator
    {"id": 24, "name": "Трёхмодульный дом", "price": 2999, "collection_id": 9, "image": "creator1.jpg"},
    {"id": 25, "name": "Биг-Бен", "price": 12999, "collection_id": 9, "image": "creator2.jpg"},
    # Duplo
    {"id": 26, "name": "Ферма с животными", "price": 2499, "collection_id": 10, "image": "duplo1.jpg"},
    {"id": 27, "name": "Пожарная машина Duplo", "price": 2999, "collection_id": 10, "image": "duplo2.jpg"},
    # Minecraft
    {"id": 28, "name": "Крепость Нижнего мира", "price": 5499, "collection_id": 11, "image": "minecraft1.jpg"},
    {"id": 29, "name": "Деревня и ферма", "price": 7499, "collection_id": 11, "image": "minecraft2.jpg"},
    {"id": 30, "name": "Крипер и Стив: встреча", "price": 4499, "collection_id": 11, "image": "minecraft3.jpg"},
    # Картины
    {"id": 31, "name": "Звёздная ночь (по Ван Гогу)", "price": 6499, "collection_id": 12, "image": "art1.jpg"},
    {"id": 32, "name": "Портрет Моны Лизы", "price": 6999, "collection_id": 12, "image": "art2.jpg"},
    {"id": 33, "name": "Космический пейзаж", "price": 9999, "collection_id": 12, "image": "art3.jpg"},
    # Властелин колец
    {"id": 34, "name": "Шир", "price": 6799, "collection_id": 13, "image": "lotr_shire.jpg"},
    {"id": 35, "name": "Барад-дур", "price": 9999, "collection_id": 13, "image": "lotr_barad_dur.jpg"},
    {"id": 36, "name": "Битва при Хельмовой Пади", "price": 4499, "collection_id": 13, "image": "lotr_helm_deep.jpg"},
    # LEGO Fortnite
    {"id": 37, "name": "Боевой автобус", "price": 6799, "collection_id": 14, "image": "fortnite_battle_bus.jpg"},
    {"id": 38, "name": "Лагерь Пили и Спаркплаг", "price": 2999, "collection_id": 14, "image": "fortnite_camp.jpg"},
    {"id": 39, "name": "Кломбо", "price": 5999, "collection_id": 14, "image": "fortnite_klombo.jpg"},
    # Дисней
    {"id": 40, "name": "Замок Золушки", "price": 5499, "collection_id": 15, "image": "disney_cinderella.jpg"},
    {"id": 41, "name": "Холодное сердце: Зачарованный лес", "price": 3799, "collection_id": 15, "image": "disney_frozen.jpg"},
    {"id": 42, "name": "Король Лев: Симба ", "price": 6799, "collection_id": 15, "image": "disney_lion_king.jpg"}
]

@app.route('/')
def index():
    return render_template('index.html', collections=collections)

@app.route('/collection/<int:collection_id>')
def collection(collection_id):
    selected_collection = next((c for c in collections if c['id'] == collection_id), None)
    collection_sets = [s for s in sets if s['collection_id'] == collection_id]
    return render_template('collection.html', collection=selected_collection, sets=collection_sets)

@app.route('/set/<int:set_id>')
def set_detail(set_id):
    selected_set = next((s for s in sets if s['id'] == set_id), None)
    return render_template('set.html', set=selected_set)

@app.route('/add_to_cart/<int:set_id>', methods=['POST'])
def add_to_cart(set_id):
    quantity = int(request.form.get('quantity', 1))
    selected_set = next((s for s in sets if s['id'] == set_id), None)
    if selected_set:
        if 'cart' not in session:
            session['cart'] = []

        item_in_cart = next((item for item in session['cart'] if item['id'] == set_id), None)
        if item_in_cart:
            item_in_cart['quantity'] += quantity
        else:
            session['cart'].append({
                'id': selected_set['id'],
                'name': selected_set['name'],
                'price': selected_set['price'],
                'quantity': quantity,
                'image': selected_set['image']
            })
        session.modified = True
    return redirect(url_for('cart'))

@app.route('/cart')
def cart():
    cart_items = session.get('cart', [])
    total_price = sum(item['price'] * item['quantity'] for item in cart_items)
    return render_template('cart.html', cart_items=cart_items, total_price=total_price)

@app.route('/remove_from_cart/<int:item_id>')
def remove_from_cart(item_id):
    if 'cart' in session:
        session['cart'] = [item for item in session['cart'] if item['id'] != item_id]
        session.modified = True
    return redirect(url_for('cart'))

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    cart_items = session.get('cart', [])
    if not cart_items:
        flash("Корзина пуста! Добавьте товары перед оформлением заказа.")
        return redirect(url_for('index'))

    total_price = sum(item['price'] * item['quantity'] for item in cart_items)

    if request.method == 'POST':
        payment_method = request.form.get('payment_method')
        order_id = str(uuid.uuid4())[:8]  # Генерация ID заказа

        # Имитация обработки платежа
        if payment_method == 'card':
            card_number = request.form.get('card_number')
            # Здесь должна быть интеграция с платёжным шлюзом (например, ЮKassa, CloudPayments)
            # Для демонстрации просто выводим данные
            print(f"Оплата картой: {card_number}, сумма: {total_price}")
        elif payment_method == 'sbp':
            phone = request.form.get('phone')

            print(f"Оплата через СБП на номер: {phone}, сумма: {total_price}")

        session['cart'] = []
        session.modified = True

        if 'orders' not in session:
            session['orders'] = []
        session['orders'].append({
            'id': order_id,
            'items': cart_items,
            'total': total_price,
            'payment_method': payment_method,
            'timestamp': datetime.datetime.now().isoformat()
        })
        session.modified = True

        flash(f"Заказ #{order_id} успешно оформлен! Спасибо за покупку.")
        return redirect(url_for('order_confirmation', order_id=order_id))

    return render_template('checkout.html', cart_items=cart_items, total_price=total_price)

@app.route('/order/<order_id>')
def order_confirmation(order_id):
    orders = session.get('orders', [])
    order = next((o for o in orders if o['id'] == order_id), None)
    if not order:
        return "Заказ не найден", 404
    return render_template('order_confirmation.html', order=order)

if __name__ == '__main__':
    app.run(debug=True)
