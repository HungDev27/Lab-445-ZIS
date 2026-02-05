from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

# Đường dẫn file lưu đơn hàng
DATA_DIR = '/app/data'
DATA_FILE = os.path.join(DATA_DIR, 'orders.json')

# Hàm tạo thư mục nếu chưa có
def ensure_data_directory():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print(f"✅ Created directory: {DATA_DIR}")

# Hàm đọc đơn hàng từ file
def load_orders():
    ensure_data_directory()
    
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                orders = json.load(f)
                print(f"📂 Loaded {len(orders)} orders from file")
                return orders
        except Exception as e:
            print(f"⚠️ Error reading file: {e}")
            return []
    else:
        print("📝 No existing data file, starting fresh")
        return []

# Hàm lưu đơn hàng vào file
def save_orders(orders):
    ensure_data_directory()
    
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(orders, f, ensure_ascii=False, indent=2)
        print(f"💾 Saved {len(orders)} orders to file")
    except Exception as e:
        print(f"❌ Error saving file: {e}")

# Khởi động: Đọc dữ liệu cũ từ file
orders = load_orders()

@app.route('/orders', methods=['POST'])
def create_order():
    # 1. Nhận dữ liệu JSON từ Client
    data = request.get_json()
    
    # 2. Validate
    if not data or 'product' not in data or 'amount' not in data:
        return jsonify({"error": "Invalid Data"}), 400
    
    # 3. Tạo đơn hàng mới
    new_order = {
        "id": len(orders) + 1,
        "product": data['product'],
        "amount": data['amount'],
        "status": "CONFIRMED"
    }
    
    # 4. Thêm vào danh sách
    orders.append(new_order)
    
    # 5. LƯU VÀO FILE (Điểm khác biệt quan trọng!)
    save_orders(orders)
    
    print(f"📦 Received Order: {new_order}")
    return jsonify(new_order), 201

@app.route('/orders', methods=['GET'])
def get_orders():
    return jsonify({"total": len(orders), "data": orders})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)