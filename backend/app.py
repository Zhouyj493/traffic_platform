# backend/app.py
from flask import Flask, jsonify
from flask_cors import CORS
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)  # 允许跨域

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

def read_json(filename):
    """读取JSON文件"""
    filepath = os.path.join(DATA_DIR, filename)
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    return None

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "name": "交通数据API",
        "version": "1.0",
        "endpoints": [
            "/api/traffic - 实时交通数据",
            "/api/congestion - 拥堵排名",
            "/api/metro - 地铁客流",
            "/api/migration - 人口迁徙",
            "/api/prediction - 拥堵预测"
        ]
    })

@app.route("/api/traffic", methods=["GET"])
def get_traffic():
    """获取实时交通数据（地图用）"""
    data = read_json("traffic.json")
    if data:
        return jsonify(data)
    return jsonify({"error": "数据暂不可用"}), 503

@app.route("/api/congestion", methods=["GET"])
def get_congestion():
    """获取拥堵排名"""
    data = read_json("congestion.json")
    if data:
        return jsonify(data)
    return jsonify({"error": "数据暂不可用"}), 503

@app.route("/api/metro", methods=["GET"])
def get_metro():
    """获取地铁客流数据"""
    data = read_json("metro.json")
    if data:
        return jsonify(data)
    return jsonify({"error": "数据暂不可用"}), 503

@app.route("/api/migration", methods=["GET"])
def get_migration():
    """获取迁徙数据"""
    data = read_json("migration.json")
    if data:
        return jsonify(data)
    return jsonify({"error": "数据暂不可用"}), 503

@app.route("/api/prediction", methods=["GET"])
def get_prediction():
    """获取预测数据"""
    data = read_json("prediction.json")
    if data:
        return jsonify(data)
    return jsonify({"error": "数据暂不可用"}), 503

# 手动触发更新（可选）
@app.route("/api/update", methods=["POST"])
def trigger_update():
    """手动触发数据更新"""
    from crawler import update_all_data
    update_all_data()
    return jsonify({"message": "数据更新已触发"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)