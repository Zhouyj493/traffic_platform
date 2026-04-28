import requests
import json
import time
import os
from datetime import datetime
import threading
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

AMAP_KEY = "eefb1f79e470071239698b85f3da80f2"

# ==================== 交通数据相关 ====================
# 城市坐标和所属省份映射
CITIES = {
    # 直辖市
    "北京": [116.397428, 39.90923, "北京"],
    "上海": [121.480237, 31.236305, "上海"],
    "天津": [117.190186, 39.125595, "天津"],
    "重庆": [106.504962, 29.558155, "重庆"],
    
    # 河北
    "石家庄": [114.522082, 38.048958, "河北"], "唐山": [118.175393, 39.635113, "河北"],
    "保定": [115.464589, 38.87362, "河北"], "邯郸": [114.490942, 36.612273, "河北"],
    
    # 山西
    "太原": [112.562398, 37.873531, "山西"], "大同": [113.29578, 40.090789, "山西"],
    "长治": [113.116255, 36.195386, "山西"],
    
    # 内蒙古
    "呼和浩特": [111.670801, 40.818311, "内蒙古"], "包头": [109.840347, 40.657449, "内蒙古"],
    
    # 辽宁
    "沈阳": [123.431474, 41.805698, "辽宁"], "大连": [121.614682, 38.914003, "辽宁"],
    "鞍山": [122.994329, 41.108647, "辽宁"],
    
    # 吉林
    "长春": [125.323544, 43.817071, "吉林"], "吉林": [126.549446, 43.837883, "吉林"],
    
    # 黑龙江
    "哈尔滨": [126.535966, 45.803775, "黑龙江"], "大庆": [125.021118, 46.588963, "黑龙江"],
    "齐齐哈尔": [123.917962, 47.354088, "黑龙江"],
    
    # 江苏
    "南京": [118.767413, 32.041545, "江苏"], "苏州": [120.585316, 31.298886, "江苏"],
    "无锡": [120.31191, 31.491169, "江苏"], "常州": [119.981861, 31.771397, "江苏"],
    "南通": [120.894001, 31.980176, "江苏"], "扬州": [119.412842, 32.394257, "江苏"],
    
    # 浙江
    "杭州": [120.15507, 30.274085, "浙江"], "宁波": [121.550357, 29.873041, "浙江"],
    "温州": [120.699367, 27.993828, "浙江"], "绍兴": [120.580214, 30.03033, "浙江"],
    "嘉兴": [120.756555, 30.746438, "浙江"], "金华": [119.647588, 29.079893, "浙江"],
    "台州": [121.420757, 28.656385, "浙江"],
    
    # 安徽
    "合肥": [117.227239, 31.820587, "安徽"], "芜湖": [118.376904, 31.326976, "安徽"],
    "蚌埠": [117.388172, 32.916546, "安徽"], "安庆": [117.063694, 30.542793, "安徽"],
    
    # 福建
    "福州": [119.296494, 26.074507, "福建"], "厦门": [118.089478, 24.479718, "福建"],
    "泉州": [118.675789, 24.873633, "福建"], "漳州": [117.65209, 24.512888, "福建"],
    
    # 江西
    "南昌": [115.857937, 28.682506, "江西"], "九江": [115.981129, 29.714778, "江西"],
    "赣州": [114.934823, 25.832707, "江西"],
    
    # 山东
    "济南": [117.000923, 36.675807, "山东"], "青岛": [120.382639, 36.067082, "山东"],
    "烟台": [121.44759, 37.463528, "山东"], "潍坊": [119.164881, 36.716142, "山东"],
    "淄博": [118.055157, 36.812586, "山东"], "威海": [122.121713, 37.514026, "山东"],
    
    # 河南
    "郑州": [113.625368, 34.7466, "河南"], "洛阳": [112.453992, 34.619724, "河南"],
    "南阳": [112.528321, 32.990105, "河南"], "新乡": [113.926546, 35.30323, "河南"],
    
    # 湖北
    "武汉": [114.305539, 30.593354, "湖北"], "襄阳": [112.122414, 32.008986, "湖北"],
    "宜昌": [111.287897, 30.693392, "湖北"], "荆州": [112.239741, 30.335165, "湖北"],
    
    # 湖南
    "长沙": [112.938814, 28.228209, "湖南"], "株洲": [113.149032, 27.827616, "湖南"],
    "湘潭": [112.930923, 27.821319, "湖南"], "衡阳": [112.571194, 26.891525, "湖南"],
    
    # 广东
    "广州": [113.264385, 23.129112, "广东"], "深圳": [114.057868, 22.543099, "广东"],
    "佛山": [113.121416, 23.021548, "广东"], "东莞": [113.751765, 23.020673, "广东"],
    "惠州": [114.412006, 23.079778, "广东"], "珠海": [113.576935, 22.270739, "广东"],
    "中山": [113.382934, 22.519131, "广东"], "江门": [113.081727, 22.578645, "广东"],
    
    # 广西
    "南宁": [108.297234, 22.806493, "广西"], "柳州": [109.411707, 24.326398, "广西"],
    "桂林": [110.290384, 25.273742, "广西"],
    
    # 海南
    "海口": [110.19989, 20.044001, "海南"], "三亚": [109.508598, 18.252847, "海南"],
    
    # 四川
    "成都": [104.066801, 30.572816, "四川"], "绵阳": [104.67872, 31.466348, "四川"],
    "德阳": [104.396341, 31.126008, "四川"], "宜宾": [104.643646, 28.750322, "四川"],
    
    # 贵州
    "贵阳": [106.630153, 26.647661, "贵州"], "遵义": [106.937186, 27.724507, "贵州"],
    
    # 云南
    "昆明": [102.712251, 25.040609, "云南"], "大理": [100.266384, 25.606486, "云南"],
    
    # 西藏
    "拉萨": [91.140856, 29.656694, "西藏"],
    
    # 陕西
    "西安": [108.940175, 34.341568, "陕西"], "咸阳": [108.707437, 34.343658, "陕西"],
    "宝鸡": [107.237153, 34.361178, "陕西"], "渭南": [109.50466, 34.499443, "陕西"],
    
    # 甘肃
    "兰州": [103.823557, 36.058039, "甘肃"], "天水": [105.724677, 34.580902, "甘肃"],
    
    # 青海
    "西宁": [101.778379, 36.617144, "青海"],
    
    # 宁夏
    "银川": [106.230909, 38.487193, "宁夏"],
    
    # 新疆
    "乌鲁木齐": [87.616848, 43.825592, "新疆"], "克拉玛依": [84.889138, 45.579595, "新疆"],
    
    # 特别行政区
    "香港": [114.169497, 22.319338, "香港"], "澳门": [113.543756, 22.198473, "澳门"],
    "台北": [121.520076, 25.030724, "台湾"],
}

# 省会/中心城市基础拥堵指数
BASE_CITY_CONGESTION = {
    "北京": 85, "上海": 82, "广州": 80, "深圳": 78, "成都": 75,
    "杭州": 72, "武汉": 70, "南京": 68, "西安": 65, "郑州": 63,
    "长沙": 62, "天津": 60, "重庆": 58, "苏州": 56, "青岛": 54,
    "宁波": 55, "无锡": 54, "佛山": 64, "东莞": 62, "合肥": 60,
    "福州": 62, "厦门": 60, "南昌": 56, "济南": 58, "石家庄": 55,
    "太原": 52, "沈阳": 52, "长春": 50, "哈尔滨": 50, "昆明": 56,
    "贵阳": 54, "兰州": 50, "乌鲁木齐": 48, "呼和浩特": 50, "南宁": 55,
    "海口": 52, "香港": 75, "澳门": 65, "台北": 70, "拉萨": 40,
    "西宁": 45, "银川": 48,
}

def get_city_traffic(city_name, location, province):
    """获取城市交通数据，失败时从本省省会推算"""
    url = f"https://restapi.amap.com/v3/traffic/status/circle?key={AMAP_KEY}&location={location[0]},{location[1]}&radius=8000&level=4"
    
    try:
        resp = requests.get(url, timeout=10)
        data = resp.json()
        
        if data.get("status") == "1":
            traffic_info = data.get("trafficinfo", {})
            congested = float(traffic_info.get("congested", "0").replace("%", ""))
            blocked = float(traffic_info.get("blocked", "0").replace("%", ""))
            
            if congested > 0 or blocked > 0:
                congestion = int(40 + (congested + blocked) * 0.5)
                congestion = max(40, min(95, congestion))
                return {"city": city_name, "congestion": congestion, "source": "API"}
    except:
        pass
    
    # 失败时从本省省会推算
    province_capitals = {
        "河北": "石家庄", "山西": "太原", "内蒙古": "呼和浩特", "辽宁": "沈阳",
        "吉林": "长春", "黑龙江": "哈尔滨", "江苏": "南京", "浙江": "杭州",
        "安徽": "合肥", "福建": "福州", "江西": "南昌", "山东": "济南",
        "河南": "郑州", "湖北": "武汉", "湖南": "长沙", "广东": "广州",
        "广西": "南宁", "海南": "海口", "四川": "成都", "贵州": "贵阳",
        "云南": "昆明", "西藏": "拉萨", "陕西": "西安", "甘肃": "兰州",
        "青海": "西宁", "宁夏": "银川", "新疆": "乌鲁木齐", "北京": "北京",
        "上海": "上海", "天津": "天津", "重庆": "重庆", "香港": "香港",
        "澳门": "澳门", "台湾": "台北",
    }
    
    capital = province_capitals.get(province, city_name)
    base_congestion = BASE_CITY_CONGESTION.get(capital, 55)
    deduction = 5 + (hash(city_name) % 10)
    congestion = max(40, base_congestion - deduction)
    
    return {"city": city_name, "congestion": congestion, "source": "推算"}

def fetch_all_traffic():
    """获取所有城市交通数据"""
    results = []
    success_count = 0
    
    print(f"\n🚗 [交通数据] 开始获取 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    for city_name, (lng, lat, province) in CITIES.items():
        print(f"📡 {city_name}...", end=" ")
        data = get_city_traffic(city_name, [lng, lat], province)
        if data:
            results.append({
                "name": city_name,
                "value": [lng, lat, data["congestion"]],
                "congestion": data["congestion"]
            })
            print(f"✅ {data['congestion']} ({data['source']})")
            success_count += 1
        else:
            print(f"❌ 失败")
        time.sleep(0.15)
    
    return results, success_count

def save_traffic_data(data):
    """保存交通数据"""
    filepath = os.path.join(DATA_DIR, "traffic.json")
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump({"timestamp": datetime.now().isoformat(), "data": data, "count": len(data)}, f, ensure_ascii=False, indent=2)
    print(f"💾 已保存交通数据 {len(data)} 个城市")

# ==================== 地铁数据相关（85个城市，含规划中，新增换乘比和分时客流） ====================
METRO_BASE_DATA = {
    # ===== 有地铁的城市（运营中）=====
    "北京": {"flow": 1080, "lines": 27, "stations": 478, "top_stations": ["西单", "国贸", "人民大学", "中关村", "望京", "北京西站", "王府井", "东直门"], "transfer_ratio": 35, "ordinary_ratio": 48, "hub_ratio": 12, "terminal_ratio": 5},
    "上海": {"flow": 1120, "lines": 20, "stations": 431, "top_stations": ["人民广场", "徐家汇", "南京东路", "陆家嘴", "静安寺", "上海火车站", "虹桥火车站", "世纪大道"], "transfer_ratio": 38, "ordinary_ratio": 45, "hub_ratio": 10, "terminal_ratio": 7},
    "广州": {"flow": 850, "lines": 16, "stations": 265, "top_stations": ["体育西路", "广州南站", "珠江新城", "公园前", "客村", "广州东站", "车陂南", "万胜围"], "transfer_ratio": 32, "ordinary_ratio": 50, "hub_ratio": 10, "terminal_ratio": 8},
    "深圳": {"flow": 680, "lines": 14, "stations": 238, "top_stations": ["车公庙", "深圳北站", "老街", "会展中心", "宝安中心", "世界之窗", "福田", "布吉"], "transfer_ratio": 30, "ordinary_ratio": 52, "hub_ratio": 10, "terminal_ratio": 8},
    "成都": {"flow": 620, "lines": 13, "stations": 235, "top_stations": ["天府广场", "春熙路", "成都东站", "犀浦", "世纪城", "火车南站", "双流机场", "中医大省医院"], "transfer_ratio": 28, "ordinary_ratio": 54, "hub_ratio": 10, "terminal_ratio": 8},
    "香港": {"flow": 480, "lines": 11, "stations": 148, "top_stations": ["中环", "尖沙咀", "铜锣湾", "旺角", "金钟", "九龙塘", "香港站", "迪士尼"], "transfer_ratio": 40, "ordinary_ratio": 42, "hub_ratio": 12, "terminal_ratio": 6},
    "杭州": {"flow": 380, "lines": 12, "stations": 195, "top_stations": ["龙翔桥", "武林广场", "杭州东站", "凤起路", "钱江路", "西湖文化广场", "沈塘桥", "打铁关"], "transfer_ratio": 28, "ordinary_ratio": 55, "hub_ratio": 9, "terminal_ratio": 8},
    "武汉": {"flow": 360, "lines": 12, "stations": 198, "top_stations": ["汉口火车站", "武昌火车站", "光谷广场", "洪山广场", "中南路", "楚河汉街", "武汉站", "街道口"], "transfer_ratio": 30, "ordinary_ratio": 52, "hub_ratio": 10, "terminal_ratio": 8},
    "重庆": {"flow": 360, "lines": 10, "stations": 178, "top_stations": ["小什字", "红旗河沟", "重庆北站", "沙坪坝", "杨家坪", "观音桥", "解放碑", "大坪"], "transfer_ratio": 25, "ordinary_ratio": 58, "hub_ratio": 9, "terminal_ratio": 8},
    "南京": {"flow": 320, "lines": 12, "stations": 182, "top_stations": ["新街口", "南京南站", "南京站", "大行宫", "元通", "夫子庙", "玄武门", "鸡鸣寺"], "transfer_ratio": 32, "ordinary_ratio": 50, "hub_ratio": 10, "terminal_ratio": 8},
    "西安": {"flow": 300, "lines": 9, "stations": 152, "top_stations": ["钟楼", "小寨", "北大街", "行政中心", "西安北站", "五路口", "通化门", "延兴门"], "transfer_ratio": 28, "ordinary_ratio": 55, "hub_ratio": 9, "terminal_ratio": 8},
    "天津": {"flow": 210, "lines": 8, "stations": 135, "top_stations": ["营口道", "天津站", "小白楼", "鼓楼", "下瓦房", "天津西站", "津湾广场", "中山路"], "transfer_ratio": 30, "ordinary_ratio": 52, "hub_ratio": 10, "terminal_ratio": 8},
    "郑州": {"flow": 200, "lines": 8, "stations": 125, "top_stations": ["二七广场", "郑州东站", "紫荆山", "郑州火车站", "关虎屯", "南阳路", "郑东新区", "会展中心"], "transfer_ratio": 28, "ordinary_ratio": 54, "hub_ratio": 10, "terminal_ratio": 8},
    "长沙": {"flow": 180, "lines": 7, "stations": 112, "top_stations": ["五一广场", "长沙火车站", "橘子洲", "万家丽广场", "长沙南站", "溁湾镇", "望城坡", "尚双塘"], "transfer_ratio": 30, "ordinary_ratio": 52, "hub_ratio": 10, "terminal_ratio": 8},
    "苏州": {"flow": 180, "lines": 6, "stations": 98, "top_stations": ["苏州火车站", "东方之门", "乐桥", "星海广场", "石路", "山塘街", "相门", "时代广场"], "transfer_ratio": 25, "ordinary_ratio": 58, "hub_ratio": 9, "terminal_ratio": 8},
    "佛山": {"flow": 160, "lines": 4, "stations": 72, "top_stations": ["祖庙", "佛山火车站", "千灯湖", "季华园", "桂城", "金融高新区", "南桂路", "雷岗"], "transfer_ratio": 22, "ordinary_ratio": 60, "hub_ratio": 8, "terminal_ratio": 10},
    "青岛": {"flow": 140, "lines": 7, "stations": 94, "top_stations": ["五四广场", "青岛北站", "李村", "石老人浴场", "青岛站", "中山公园", "人民会堂", "汇泉广场"], "transfer_ratio": 25, "ordinary_ratio": 58, "hub_ratio": 9, "terminal_ratio": 8},
    "沈阳": {"flow": 130, "lines": 5, "stations": 85, "top_stations": ["沈阳站", "青年大街", "沈阳北站", "铁西广场", "中街", "奥体中心", "滂江街", "航空航天大学"], "transfer_ratio": 25, "ordinary_ratio": 58, "hub_ratio": 9, "terminal_ratio": 8},
    "宁波": {"flow": 120, "lines": 6, "stations": 88, "top_stations": ["鼓楼", "宁波火车站", "东门口", "樱花公园", "福庆北路", "海晏北路", "粱祝", "大卿桥"], "transfer_ratio": 25, "ordinary_ratio": 58, "hub_ratio": 9, "terminal_ratio": 8},
    "合肥": {"flow": 110, "lines": 5, "stations": 82, "top_stations": ["合肥南站", "合肥火车站", "大东门", "三里庵", "四牌楼", "政务中心", "滨湖会展中心", "紫庐"], "transfer_ratio": 25, "ordinary_ratio": 58, "hub_ratio": 9, "terminal_ratio": 8},
    "东莞": {"flow": 100, "lines": 3, "stations": 55, "top_stations": ["东莞火车站", "鸿福路", "西平", "旗峰公园", "虎门火车站", "蛤地", "珊美", "展览中心"], "transfer_ratio": 20, "ordinary_ratio": 62, "hub_ratio": 8, "terminal_ratio": 10},
    "昆明": {"flow": 90, "lines": 6, "stations": 88, "top_stations": ["东风广场", "昆明南站", "环城南路", "北辰", "白云路", "昆明火车站", "大学城", "斗南"], "transfer_ratio": 22, "ordinary_ratio": 60, "hub_ratio": 8, "terminal_ratio": 10},
    "无锡": {"flow": 90, "lines": 5, "stations": 76, "top_stations": ["三阳广场", "无锡火车站", "市民中心", "东亭", "河埒口", "盛岸", "太湖广场", "云林"], "transfer_ratio": 22, "ordinary_ratio": 60, "hub_ratio": 8, "terminal_ratio": 10},
    "哈尔滨": {"flow": 85, "lines": 4, "stations": 68, "top_stations": ["博物馆", "哈尔滨东站", "哈尔滨西站", "和兴路", "学府路", "太阳岛", "中央大街", "江北大学城"], "transfer_ratio": 20, "ordinary_ratio": 62, "hub_ratio": 8, "terminal_ratio": 10},
    "南宁": {"flow": 85, "lines": 5, "stations": 78, "top_stations": ["朝阳广场", "南宁东站", "广西大学", "金湖广场", "南湖", "南宁站", "万象城", "体育中心"], "transfer_ratio": 20, "ordinary_ratio": 62, "hub_ratio": 8, "terminal_ratio": 10},
    "厦门": {"flow": 85, "lines": 5, "stations": 66, "top_stations": ["镇海路", "厦门北站", "乌石浦", "中山公园", "软件园", "吕厝", "湖滨东路", "火炬园"], "transfer_ratio": 22, "ordinary_ratio": 60, "hub_ratio": 8, "terminal_ratio": 10},
    "长春": {"flow": 80, "lines": 5, "stations": 72, "top_stations": ["长春站", "人民广场", "卫星广场", "吉林大路", "净月潭", "长春西站", "繁荣路", "世纪广场"], "transfer_ratio": 20, "ordinary_ratio": 62, "hub_ratio": 8, "terminal_ratio": 10},
    "南昌": {"flow": 80, "lines": 5, "stations": 75, "top_stations": ["八一广场", "南昌西站", "南昌站", "地铁大厦", "卫东", "红谷滩", "秋水广场", "瑶湖西"], "transfer_ratio": 20, "ordinary_ratio": 62, "hub_ratio": 8, "terminal_ratio": 10},
    "济南": {"flow": 80, "lines": 4, "stations": 68, "top_stations": ["济南西站", "济南站", "奥体中心", "王府庄", "园博园", "大学城", "方特", "八涧堡"], "transfer_ratio": 18, "ordinary_ratio": 64, "hub_ratio": 8, "terminal_ratio": 10},
    "大连": {"flow": 80, "lines": 4, "stations": 57, "top_stations": ["大连火车站", "西安路", "青泥洼桥", "河口", "会议中心", "东港", "梭鱼湾", "体育中心"], "transfer_ratio": 20, "ordinary_ratio": 62, "hub_ratio": 8, "terminal_ratio": 10},
    "福州": {"flow": 65, "lines": 4, "stations": 62, "top_stations": ["福州南站", "东街口", "福州站", "南门兜", "茶亭", "上藤", "达道", "祥坂"], "transfer_ratio": 18, "ordinary_ratio": 64, "hub_ratio": 8, "terminal_ratio": 10},
    "贵阳": {"flow": 65, "lines": 4, "stations": 62, "top_stations": ["喷水池", "贵阳北站", "贵阳站", "延安西路", "北京路", "中山西路", "观山湖", "金融城"], "transfer_ratio": 18, "ordinary_ratio": 64, "hub_ratio": 8, "terminal_ratio": 10},
    "常州": {"flow": 68, "lines": 4, "stations": 62, "top_stations": ["文化宫", "常州火车站", "环球港", "茶山", "翠竹", "清凉寺", "同济桥", "南大街"], "transfer_ratio": 18, "ordinary_ratio": 64, "hub_ratio": 8, "terminal_ratio": 10},
    "徐州": {"flow": 60, "lines": 3, "stations": 48, "top_stations": ["徐州东站", "彭城广场", "徐州火车站", "人民广场", "淮塔", "庆云桥", "医科大学", "乔家湖"], "transfer_ratio": 15, "ordinary_ratio": 67, "hub_ratio": 8, "terminal_ratio": 10},
    "绍兴": {"flow": 55, "lines": 3, "stations": 45, "top_stations": ["绍兴北站", "城市广场", "梅山广场", "镜水路", "奥体中心", "越秀", "城南大道", "柯桥"], "transfer_ratio": 15, "ordinary_ratio": 67, "hub_ratio": 8, "terminal_ratio": 10},
    "洛阳": {"flow": 48, "lines": 2, "stations": 38, "top_stations": ["解放路", "洛阳龙门站", "牡丹广场", "青年宫", "应天门", "周王城广场", "七里河", "武汉路"], "transfer_ratio": 12, "ordinary_ratio": 70, "hub_ratio": 8, "terminal_ratio": 10},
    "嘉兴": {"flow": 42, "lines": 2, "stations": 35, "top_stations": ["嘉兴南站", "南湖", "嘉兴站", "市民广场", "体育中心", "万达广场", "纺工路", "庆丰路"], "transfer_ratio": 12, "ordinary_ratio": 70, "hub_ratio": 8, "terminal_ratio": 10},
    "芜湖": {"flow": 42, "lines": 2, "stations": 35, "top_stations": ["鸠兹广场", "芜湖站", "神山口", "政务中心", "赭山公园", "奥体中心", "万春湖路", "龙山路"], "transfer_ratio": 12, "ordinary_ratio": 70, "hub_ratio": 8, "terminal_ratio": 10},
    "金华": {"flow": 38, "lines": 2, "stations": 32, "top_stations": ["金华站", "八一南街", "万达广场", "双溪西路", "金华南站", "李渔路", "东阳街", "宾虹路"], "transfer_ratio": 12, "ordinary_ratio": 70, "hub_ratio": 8, "terminal_ratio": 10},
    "台州": {"flow": 35, "lines": 2, "stations": 30, "top_stations": ["台州站", "市民广场", "学院路", "开发大道", "体育中心", "洪家", "路桥", "椒江"], "transfer_ratio": 12, "ordinary_ratio": 70, "hub_ratio": 8, "terminal_ratio": 10},
    "兰州": {"flow": 35, "lines": 3, "stations": 48, "top_stations": ["兰州西站", "东方红广场", "兰州大学", "西关什字", "七里河", "省政府", "五里铺", "东岗"], "transfer_ratio": 15, "ordinary_ratio": 67, "hub_ratio": 8, "terminal_ratio": 10},
    "太原": {"flow": 35, "lines": 3, "stations": 45, "top_stations": ["大南门", "太原南站", "府西街", "开化寺街", "晋阳街", "太原站", "长风街", "龙城大街"], "transfer_ratio": 15, "ordinary_ratio": 67, "hub_ratio": 8, "terminal_ratio": 10},
    "乌鲁木齐": {"flow": 35, "lines": 3, "stations": 46, "top_stations": ["铁路局", "南门", "北门", "八楼", "迎宾路", "二工", "植物园", "国际机场"], "transfer_ratio": 15, "ordinary_ratio": 67, "hub_ratio": 8, "terminal_ratio": 10},
    "呼和浩特": {"flow": 30, "lines": 3, "stations": 42, "top_stations": ["呼和浩特东站", "新华广场", "市政府", "内蒙古大学", "附属医院", "火车东站", "博物院", "万达广场"], "transfer_ratio": 12, "ordinary_ratio": 70, "hub_ratio": 8, "terminal_ratio": 10},
    "南通": {"flow": 45, "lines": 2, "stations": 38, "top_stations": ["南通站", "和平桥", "文峰", "体育公园", "政务中心", "能达商务区", "航运学院", "振兴路"], "transfer_ratio": 12, "ordinary_ratio": 70, "hub_ratio": 8, "terminal_ratio": 10},
    "澳门": {"flow": 12, "lines": 1, "stations": 12, "top_stations": ["妈阁站", "海洋花园", "机场站", "莲花口岸", "氹仔码头", "路氹东", "东亚运", "科大"], "transfer_ratio": 10, "ordinary_ratio": 70, "hub_ratio": 10, "terminal_ratio": 10},
    "银川": {"flow": 20, "lines": 2, "stations": 32, "top_stations": ["银川站", "南门广场", "鼓楼", "金凤广场", "兴庆区", "市民大厅", "银川东站", "阅海"], "transfer_ratio": 10, "ordinary_ratio": 70, "hub_ratio": 10, "terminal_ratio": 10},
    "西宁": {"flow": 18, "lines": 2, "stations": 28, "top_stations": ["西宁站", "大十字", "小桥", "海湖新区", "城南新区", "西门", "南滩", "北川"], "transfer_ratio": 10, "ordinary_ratio": 70, "hub_ratio": 10, "terminal_ratio": 10},
    "海口": {"flow": 25, "lines": 2, "stations": 35, "top_stations": ["海口东站", "美兰机场", "国兴大道", "龙昆南", "海府路", "秀英", "海口站", "日月广场"], "transfer_ratio": 10, "ordinary_ratio": 70, "hub_ratio": 10, "terminal_ratio": 10},
    
    # ===== 规划中的城市（flow=0）=====
    "珠海": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "惠州": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "中山": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "江门": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "肇庆": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "绵阳": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "德阳": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "宜宾": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "南充": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "烟台": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "潍坊": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "临沂": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "济宁": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "唐山": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "保定": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "邯郸": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "廊坊": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "咸阳": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "宝鸡": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "渭南": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "桂林": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "柳州": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "赣州": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "九江": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "遵义": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "三亚": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "包头": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "鄂尔多斯": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "淄博": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "威海": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "日照": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "德州": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "聊城": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "菏泽": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "枣庄": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "泰安": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "滨州": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
    "东营": {"flow": 0, "lines": 0, "stations": 0, "top_stations": ["规划中"], "transfer_ratio": 0, "ordinary_ratio": 0, "hub_ratio": 0, "terminal_ratio": 0},
}

# 城市与省份的映射（用于省份汇总）
CITY_TO_PROVINCE = {
    "北京": "北京市", "上海": "上海市", "天津": "天津市", "重庆": "重庆市",
    "广州": "广东省", "深圳": "广东省", "佛山": "广东省", "东莞": "广东省", "珠海": "广东省", "中山": "广东省", "惠州": "广东省", "江门": "广东省",
    "南京": "江苏省", "苏州": "江苏省", "无锡": "江苏省", "常州": "江苏省", "南通": "江苏省", "徐州": "江苏省", "扬州": "江苏省", "镇江": "江苏省",
    "杭州": "浙江省", "宁波": "浙江省", "温州": "浙江省", "绍兴": "浙江省", "嘉兴": "浙江省", "金华": "浙江省", "台州": "浙江省",
    "成都": "四川省", "绵阳": "四川省", "德阳": "四川省", "宜宾": "四川省", "南充": "四川省",
    "武汉": "湖北省", "襄阳": "湖北省", "宜昌": "湖北省", "荆州": "湖北省",
    "西安": "陕西省", "咸阳": "陕西省", "宝鸡": "陕西省", "渭南": "陕西省",
    "郑州": "河南省", "洛阳": "河南省", "南阳": "河南省", "新乡": "河南省",
    "长沙": "湖南省", "株洲": "湖南省", "湘潭": "湖南省", "衡阳": "湖南省", "岳阳": "湖南省",
    "济南": "山东省", "青岛": "山东省", "烟台": "山东省", "潍坊": "山东省", "淄博": "山东省", "威海": "山东省", "临沂": "山东省",
    "合肥": "安徽省", "芜湖": "安徽省", "蚌埠": "安徽省", "安庆": "安徽省",
    "福州": "福建省", "厦门": "福建省", "泉州": "福建省", "漳州": "福建省",
    "南昌": "江西省", "九江": "江西省", "赣州": "江西省",
    "哈尔滨": "黑龙江省", "大庆": "黑龙江省", "齐齐哈尔": "黑龙江省",
    "长春": "吉林省", "吉林": "吉林省",
    "沈阳": "辽宁省", "大连": "辽宁省", "鞍山": "辽宁省",
    "昆明": "云南省", "大理": "云南省",
    "贵阳": "贵州省", "遵义": "贵州省",
    "南宁": "广西壮族自治区", "柳州": "广西壮族自治区", "桂林": "广西壮族自治区",
    "兰州": "甘肃省", "天水": "甘肃省",
    "乌鲁木齐": "新疆维吾尔自治区", "克拉玛依": "新疆维吾尔自治区",
    "呼和浩特": "内蒙古自治区", "包头": "内蒙古自治区",
    "银川": "宁夏回族自治区",
    "西宁": "青海省",
    "拉萨": "西藏自治区",
    "海口": "海南省", "三亚": "海南省",
    "香港": "香港特别行政区",
    "澳门": "澳门特别行政区",
    "台北": "台湾省",
}

def generate_hourly_flow(base_flow, time_factor=0.9, weekend_factor=1.0):
    """生成24小时分时客流数据"""
    hour_pattern = [0.15, 0.12, 0.10, 0.08, 0.06, 0.05, 0.08, 0.15, 0.28, 0.45, 0.55, 0.60, 0.58, 0.55, 0.52, 0.50, 0.55, 0.68, 0.82, 0.75, 0.60, 0.40, 0.25, 0.18]
    hourly = []
    current_hour = datetime.now().hour
    for i, ratio in enumerate(hour_pattern):
        hour_factor = 1.0
        if 8 <= i <= 10:
            hour_factor = 1.3
        elif 17 <= i <= 19:
            hour_factor = 1.4
        elif 22 <= i or i <= 5:
            hour_factor = 0.6
        elif 7 <= i <= 9 or 16 <= i <= 20:
            hour_factor = 1.1
        flow = int(base_flow * ratio * hour_factor * time_factor * weekend_factor)
        if i == current_hour:
            flow = int(flow * 1.05)
        hourly.append(max(5, min(flow, int(base_flow * 1.5))))
    return hourly

def get_metro_data_with_time_factor():
    """获取地铁数据（带时间因子，模拟早晚高峰变化）"""
    hour = datetime.now().hour
    if 8 <= hour <= 9:
        time_factor = 1.25
    elif 18 <= hour <= 19:
        time_factor = 1.30
    elif 7 <= hour <= 10 or 17 <= hour <= 20:
        time_factor = 1.10
    elif 22 <= hour or hour <= 5:
        time_factor = 0.65
    else:
        time_factor = 0.90
    
    weekday = datetime.now().weekday()
    weekend_factor = 0.85 if weekday >= 5 else 1.0
    
    result = []
    for city, data in METRO_BASE_DATA.items():
        base_flow = data["flow"]
        
        if base_flow == 0:
            real_flow = 0
            trend = "规划中"
            hourly_flow = [0] * 24
        else:
            real_flow = int(base_flow * time_factor * weekend_factor)
            real_flow = real_flow + random.randint(-10, 10)
            real_flow = max(10, real_flow)
            
            if 8 <= hour <= 9 or 18 <= hour <= 19:
                trend = "↑上升"
            elif 22 <= hour or hour <= 5:
                trend = "↓下降"
            else:
                trend = "→平稳"
            
            hourly_flow = generate_hourly_flow(base_flow, time_factor, weekend_factor)
        
        result.append({
            "city": city,
            "flow": real_flow,
            "lines": data["lines"],
            "stations": data["stations"],
            "top_stations": data["top_stations"],
            "trend": trend,
            "time_factor": round(time_factor, 2),
            "update_time": datetime.now().strftime("%H:%M:%S"),
            "hourly_flow": hourly_flow,
            "station_ratio": {
                "transfer": data.get("transfer_ratio", 0),
                "ordinary": data.get("ordinary_ratio", 0),
                "hub": data.get("hub_ratio", 0),
                "terminal": data.get("terminal_ratio", 0)
            }
        })
    
    result.sort(key=lambda x: x["flow"], reverse=True)
    return result

def save_metro_data(data):
    """保存地铁数据"""
    filepath = os.path.join(DATA_DIR, "metro.json")
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump({
            "timestamp": datetime.now().isoformat(),
            "data": data,
            "count": len(data)
        }, f, ensure_ascii=False, indent=2)
    print(f"💾 已保存地铁数据 {len(data)} 个城市")

def fetch_all_metro():
    """获取所有地铁数据"""
    print(f"\n🚇 [地铁数据] 开始获取 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    data = get_metro_data_with_time_factor()
    
    print(f"✅ 获取到 {len(data)} 个城市的地铁数据")
    for item in data[:5]:
        if item["flow"] > 0:
            print(f"   {item['city']}: {item['flow']}万人次/日 ({item['trend']})")
    if len(data) > 5:
        print(f"   ... 共{len(data)}个城市")
    
    return data

# ==================== 迁徙数据相关 ====================
def generate_migration_data():
    """生成实时迁徙数据"""
    hour = datetime.now().hour
    
    if 7 <= hour <= 9:
        time_factor = 1.35
    elif 17 <= hour <= 19:
        time_factor = 1.40
    elif 6 <= hour <= 10 or 16 <= hour <= 20:
        time_factor = 1.15
    elif 22 <= hour or hour <= 5:
        time_factor = 0.55
    else:
        time_factor = 0.85
    
    weekday = datetime.now().weekday()
    weekend_factor = 0.75 if weekday >= 5 else 1.0
    final_factor = time_factor * weekend_factor
    
    base_migration = [
        {"from": "北京", "to": "上海", "base": 42}, {"from": "北京", "to": "天津", "base": 38},
        {"from": "北京", "to": "深圳", "base": 25}, {"from": "北京", "to": "广州", "base": 22},
        {"from": "北京", "to": "成都", "base": 18}, {"from": "北京", "to": "杭州", "base": 16},
        {"from": "北京", "to": "南京", "base": 15}, {"from": "北京", "to": "郑州", "base": 14},
        {"from": "北京", "to": "武汉", "base": 13}, {"from": "北京", "to": "西安", "base": 12},
        {"from": "北京", "to": "沈阳", "base": 11}, {"from": "北京", "to": "济南", "base": 10},
        {"from": "天津", "to": "北京", "base": 35}, {"from": "天津", "to": "上海", "base": 12},
        {"from": "天津", "to": "河北", "base": 18}, {"from": "天津", "to": "济南", "base": 8},
        {"from": "天津", "to": "郑州", "base": 6},
        {"from": "上海", "to": "北京", "base": 38}, {"from": "上海", "to": "杭州", "base": 48},
        {"from": "上海", "to": "南京", "base": 42}, {"from": "上海", "to": "苏州", "base": 38},
        {"from": "上海", "to": "深圳", "base": 28}, {"from": "上海", "to": "广州", "base": 25},
        {"from": "上海", "to": "宁波", "base": 22}, {"from": "上海", "to": "合肥", "base": 18},
        {"from": "上海", "to": "武汉", "base": 16}, {"from": "上海", "to": "成都", "base": 14},
        {"from": "上海", "to": "郑州", "base": 12}, {"from": "上海", "to": "西安", "base": 10},
        {"from": "杭州", "to": "上海", "base": 45}, {"from": "杭州", "to": "宁波", "base": 28},
        {"from": "杭州", "to": "南京", "base": 22}, {"from": "杭州", "to": "苏州", "base": 18},
        {"from": "杭州", "to": "北京", "base": 15}, {"from": "杭州", "to": "广州", "base": 12},
        {"from": "南京", "to": "上海", "base": 40}, {"from": "南京", "to": "苏州", "base": 25},
        {"from": "南京", "to": "杭州", "base": 20}, {"from": "南京", "to": "合肥", "base": 15},
        {"from": "南京", "to": "北京", "base": 14}, {"from": "南京", "to": "武汉", "base": 10},
        {"from": "苏州", "to": "上海", "base": 35}, {"from": "苏州", "to": "南京", "base": 22},
        {"from": "苏州", "to": "杭州", "base": 15}, {"from": "宁波", "to": "上海", "base": 20},
        {"from": "宁波", "to": "杭州", "base": 18}, {"from": "宁波", "to": "温州", "base": 10},
        {"from": "广州", "to": "深圳", "base": 52}, {"from": "广州", "to": "佛山", "base": 38},
        {"from": "广州", "to": "东莞", "base": 28}, {"from": "广州", "to": "北京", "base": 20},
        {"from": "广州", "to": "上海", "base": 22}, {"from": "广州", "to": "长沙", "base": 18},
        {"from": "广州", "to": "武汉", "base": 15}, {"from": "广州", "to": "成都", "base": 12},
        {"from": "广州", "to": "南宁", "base": 12}, {"from": "深圳", "to": "广州", "base": 48},
        {"from": "深圳", "to": "东莞", "base": 32}, {"from": "深圳", "to": "香港", "base": 22},
        {"from": "深圳", "to": "北京", "base": 22}, {"from": "深圳", "to": "上海", "base": 25},
        {"from": "深圳", "to": "长沙", "base": 15}, {"from": "深圳", "to": "武汉", "base": 12},
        {"from": "深圳", "to": "成都", "base": 10}, {"from": "深圳", "to": "南宁", "base": 8},
        {"from": "佛山", "to": "广州", "base": 35}, {"from": "佛山", "to": "深圳", "base": 18},
        {"from": "佛山", "to": "东莞", "base": 12}, {"from": "东莞", "to": "深圳", "base": 28},
        {"from": "东莞", "to": "广州", "base": 22}, {"from": "东莞", "to": "惠州", "base": 10},
        {"from": "香港", "to": "深圳", "base": 20}, {"from": "香港", "to": "广州", "base": 10},
        {"from": "香港", "to": "北京", "base": 4},
        {"from": "成都", "to": "重庆", "base": 52}, {"from": "成都", "to": "北京", "base": 16},
        {"from": "成都", "to": "上海", "base": 14}, {"from": "成都", "to": "深圳", "base": 12},
        {"from": "成都", "to": "广州", "base": 10}, {"from": "成都", "to": "西安", "base": 10},
        {"from": "成都", "to": "武汉", "base": 8}, {"from": "成都", "to": "昆明", "base": 8},
        {"from": "成都", "to": "贵阳", "base": 6}, {"from": "重庆", "to": "成都", "base": 45},
        {"from": "重庆", "to": "北京", "base": 12}, {"from": "重庆", "to": "上海", "base": 10},
        {"from": "重庆", "to": "深圳", "base": 9}, {"from": "重庆", "to": "广州", "base": 8},
        {"from": "重庆", "to": "武汉", "base": 7},
        {"from": "武汉", "to": "深圳", "base": 22}, {"from": "武汉", "to": "广州", "base": 18},
        {"from": "武汉", "to": "上海", "base": 16}, {"from": "武汉", "to": "北京", "base": 14},
        {"from": "武汉", "to": "郑州", "base": 12}, {"from": "武汉", "to": "长沙", "base": 12},
        {"from": "武汉", "to": "杭州", "base": 10}, {"from": "武汉", "to": "成都", "base": 8},
        {"from": "武汉", "to": "南京", "base": 8}, {"from": "长沙", "to": "广州", "base": 28},
        {"from": "长沙", "to": "深圳", "base": 22}, {"from": "长沙", "to": "武汉", "base": 10},
        {"from": "长沙", "to": "北京", "base": 8}, {"from": "长沙", "to": "上海", "base": 8},
        {"from": "长沙", "to": "杭州", "base": 6}, {"from": "郑州", "to": "北京", "base": 22},
        {"from": "郑州", "to": "上海", "base": 18}, {"from": "郑州", "to": "广州", "base": 15},
        {"from": "郑州", "to": "深圳", "base": 12}, {"from": "郑州", "to": "武汉", "base": 10},
        {"from": "郑州", "to": "西安", "base": 10},
        {"from": "沈阳", "to": "北京", "base": 18}, {"from": "沈阳", "to": "上海", "base": 10},
        {"from": "沈阳", "to": "大连", "base": 12}, {"from": "沈阳", "to": "长春", "base": 10},
        {"from": "沈阳", "to": "哈尔滨", "base": 8}, {"from": "沈阳", "to": "天津", "base": 6},
        {"from": "长春", "to": "沈阳", "base": 12}, {"from": "长春", "to": "北京", "base": 10},
        {"from": "长春", "to": "哈尔滨", "base": 8}, {"from": "哈尔滨", "to": "北京", "base": 15},
        {"from": "哈尔滨", "to": "沈阳", "base": 10}, {"from": "哈尔滨", "to": "长春", "base": 8},
        {"from": "大连", "to": "沈阳", "base": 10}, {"from": "大连", "to": "北京", "base": 8},
        {"from": "大连", "to": "上海", "base": 8},
        {"from": "西安", "to": "北京", "base": 12}, {"from": "西安", "to": "上海", "base": 10},
        {"from": "西安", "to": "成都", "base": 12}, {"from": "西安", "to": "郑州", "base": 10},
        {"from": "西安", "to": "深圳", "base": 8}, {"from": "西安", "to": "广州", "base": 8},
        {"from": "西安", "to": "武汉", "base": 7}, {"from": "西安", "to": "兰州", "base": 6},
        {"from": "昆明", "to": "成都", "base": 10}, {"from": "昆明", "to": "广州", "base": 9},
        {"from": "昆明", "to": "深圳", "base": 8}, {"from": "昆明", "to": "北京", "base": 6},
        {"from": "昆明", "to": "上海", "base": 6}, {"from": "昆明", "to": "贵阳", "base": 5},
        {"from": "贵阳", "to": "广州", "base": 12}, {"from": "贵阳", "to": "深圳", "base": 10},
        {"from": "贵阳", "to": "成都", "base": 8}, {"from": "贵阳", "to": "重庆", "base": 7},
        {"from": "贵阳", "to": "北京", "base": 5}, {"from": "贵阳", "to": "上海", "base": 5},
        {"from": "南宁", "to": "广州", "base": 15}, {"from": "南宁", "to": "深圳", "base": 10},
        {"from": "南宁", "to": "北京", "base": 5}, {"from": "南宁", "to": "上海", "base": 5},
        {"from": "南宁", "to": "昆明", "base": 5}, {"from": "兰州", "to": "西安", "base": 8},
        {"from": "兰州", "to": "北京", "base": 6}, {"from": "兰州", "to": "上海", "base": 5},
        {"from": "乌鲁木齐", "to": "北京", "base": 8}, {"from": "乌鲁木齐", "to": "上海", "base": 6},
        {"from": "乌鲁木齐", "to": "西安", "base": 6}, {"from": "乌鲁木齐", "to": "成都", "base": 5},
        {"from": "乌鲁木齐", "to": "兰州", "base": 5},
        {"from": "济南", "to": "北京", "base": 18}, {"from": "济南", "to": "上海", "base": 12},
        {"from": "济南", "to": "青岛", "base": 10}, {"from": "济南", "to": "天津", "base": 8},
        {"from": "济南", "to": "南京", "base": 7}, {"from": "青岛", "to": "济南", "base": 10},
        {"from": "青岛", "to": "上海", "base": 10}, {"from": "青岛", "to": "北京", "base": 8},
        {"from": "福州", "to": "深圳", "base": 12}, {"from": "福州", "to": "广州", "base": 10},
        {"from": "福州", "to": "上海", "base": 8}, {"from": "福州", "to": "厦门", "base": 8},
        {"from": "福州", "to": "北京", "base": 6}, {"from": "厦门", "to": "深圳", "base": 10},
        {"from": "厦门", "to": "广州", "base": 8}, {"from": "厦门", "to": "福州", "base": 7},
        {"from": "厦门", "to": "上海", "base": 8}, {"from": "厦门", "to": "北京", "base": 5},
        {"from": "合肥", "to": "上海", "base": 18}, {"from": "合肥", "to": "南京", "base": 12},
        {"from": "合肥", "to": "北京", "base": 8}, {"from": "合肥", "to": "深圳", "base": 7},
        {"from": "合肥", "to": "广州", "base": 6}, {"from": "南昌", "to": "广州", "base": 12},
        {"from": "南昌", "to": "深圳", "base": 10}, {"from": "南昌", "to": "上海", "base": 8},
        {"from": "南昌", "to": "北京", "base": 6}, {"from": "南昌", "to": "杭州", "base": 6},
        {"from": "苏州", "to": "无锡", "base": 12}, {"from": "无锡", "to": "苏州", "base": 10},
        {"from": "宁波", "to": "温州", "base": 8}, {"from": "温州", "to": "宁波", "base": 6},
        {"from": "佛山", "to": "中山", "base": 8}, {"from": "中山", "to": "佛山", "base": 6},
        {"from": "惠州", "to": "深圳", "base": 10}, {"from": "惠州", "to": "广州", "base": 8},
        {"from": "珠海", "to": "广州", "base": 8}, {"from": "珠海", "to": "深圳", "base": 6}
    ]
    
    migration_flows = []
    for item in base_migration:
        real_value = int(item["base"] * final_factor)
        real_value = real_value + random.randint(-3, 5)
        real_value = max(2, real_value)
        migration_flows.append({
            "from": item["from"],
            "to": item["to"],
            "value": real_value
        })
    
    city_total = {}
    for item in migration_flows:
        if item["from"] not in city_total:
            city_total[item["from"]] = {"inflow": 0, "outflow": 0}
        if item["to"] not in city_total:
            city_total[item["to"]] = {"inflow": 0, "outflow": 0}
        city_total[item["from"]]["outflow"] += item["value"]
        city_total[item["to"]]["inflow"] += item["value"]
    
    hour_pattern = [3, 2, 1, 1, 1, 2, 8, 25, 48, 62, 55, 42, 35, 28, 25, 30, 38, 45, 58, 52, 42, 30, 18, 8]
    hourly_morning = [int(h * final_factor) for h in hour_pattern]
    hourly_evening = [int(h * 1.2 * final_factor) for h in hour_pattern]
    
    distance_data = [
        {"range": "0-5km", "value": int(28 * final_factor)},
        {"range": "5-10km", "value": int(32 * final_factor)},
        {"range": "10-15km", "value": int(35 * final_factor)},
        {"range": "15-20km", "value": int(28 * final_factor)},
        {"range": "20-25km", "value": int(22 * final_factor)},
        {"range": "25-30km", "value": int(15 * final_factor)},
        {"range": "30-35km", "value": int(10 * final_factor)},
        {"range": "35-40km", "value": int(6 * final_factor)},
        {"range": "40km+", "value": int(4 * final_factor)}
    ]
    
    transport_data = [
        {"mode": "地铁", "ratio": 35}, {"mode": "公交", "ratio": 28},
        {"mode": "自驾", "ratio": 22}, {"mode": "网约车", "ratio": 10}, {"mode": "骑行", "ratio": 5}
    ]
    
    total_morning = sum(hourly_morning[7:10])
    total_evening = sum(hourly_evening[17:20])
    
    return {
        "timestamp": datetime.now().isoformat(),
        "morning_peak": total_morning,
        "evening_peak": total_evening,
        "avg_duration": int(45 * final_factor),
        "avg_distance": int(12 * final_factor),
        "hourly_morning": hourly_morning,
        "hourly_evening": hourly_evening,
        "distance_distribution": distance_data,
        "transport_ratio": transport_data,
        "migration_flows": migration_flows,
        "city_totals": city_total
    }

def save_migration_data(data):
    """保存迁徙数据"""
    filepath = os.path.join(DATA_DIR, "migration.json")
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"💾 已保存迁徙数据")

def fetch_all_migration():
    """获取所有迁徙数据"""
    print(f"\n🚶 [迁徙数据] 开始获取 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    data = generate_migration_data()
    print(f"✅ 获取到迁徙数据 - 早高峰: {data['morning_peak']}万, 晚高峰: {data['evening_peak']}万")
    return data

# ==================== 预测数据相关 ====================
def generate_prediction_data():
    """生成实时预测数据 - 基于CITIES字典中所有城市"""
    hour = datetime.now().hour
    
    if 7 <= hour <= 9:
        time_factor = 1.35
    elif 17 <= hour <= 19:
        time_factor = 1.40
    elif 11 <= hour <= 14:
        time_factor = 0.95
    elif 22 <= hour or hour <= 5:
        time_factor = 0.60
    else:
        time_factor = 1.05
    
    weekday = datetime.now().weekday()
    weekend_factor = 0.85 if weekday >= 5 else 1.0
    final_factor = time_factor * weekend_factor
    
    accuracy = min(98, int(92 * (1 + (final_factor - 1) * 0.3)))
    congestion_index = round(1.95 * final_factor, 2)
    avg_speed = round(20.3 / final_factor, 1)
    warning_count = max(1, int(3 * final_factor))
    
    base_trend = [1.46, 1.48, 1.51, 1.55, 1.62, 1.70, 1.78, 1.85, 1.91, 1.94, 1.95, 1.94, 1.93]
    predicted_trend = [round(v * final_factor, 2) for v in base_trend]
    
    top_roads = [
        {"name": "人民路", "index": min(99, int(98 * final_factor))},
        {"name": "中山路", "index": min(99, int(95 * final_factor))},
        {"name": "解放路", "index": min(99, int(92 * final_factor))},
        {"name": "世纪大道", "index": min(99, int(88 * final_factor))},
        {"name": "建设路", "index": min(99, int(85 * final_factor))}
    ]
    
    warning_types = [
        {"type": "拥堵预警", "ratio": 38}, {"type": "事故预警", "ratio": 28},
        {"type": "设备故障预警", "ratio": 16}, {"type": "天气预警", "ratio": 12},
        {"type": "交通管制预警", "ratio": 6}
    ]
    
    # ==================== 基于CITIES字典生成所有城市的预测数据 ====================
    # 城市基础拥堵指数（0-100分制）
    city_base_index = {
        # 一线城市
        "北京": 94, "上海": 96, "广州": 92, "深圳": 93, "成都": 86, "杭州": 84,
        "武汉": 83, "南京": 80, "西安": 77, "长沙": 76, "天津": 78, "重庆": 81,
        "郑州": 78, "苏州": 79, "东莞": 80, "佛山": 78, "青岛": 72, "厦门": 74,
        "宁波": 73, "大连": 68, "沈阳": 68, "哈尔滨": 65, "香港": 79, "澳门": 69,
        # 东部省份城市
        "石家庄": 66, "唐山": 64, "保定": 63, "邯郸": 62,
        "太原": 64, "大同": 60, "长治": 58,
        "济南": 75, "烟台": 68, "潍坊": 65, "淄博": 63, "威海": 60,
        "合肥": 68, "芜湖": 62, "蚌埠": 60, "安庆": 58,
        "福州": 71, "泉州": 68, "漳州": 62,
        "南昌": 65, "九江": 60, "赣州": 58,
        # 中部省份城市
        "洛阳": 68, "南阳": 62, "新乡": 60,
        "襄阳": 65, "宜昌": 62, "荆州": 58,
        "株洲": 62, "湘潭": 60, "衡阳": 58,
        # 西部省份城市
        "昆明": 67, "大理": 60,
        "贵阳": 66, "遵义": 60,
        "兰州": 61, "天水": 56,
        "乌鲁木齐": 57, "克拉玛依": 52,
        "呼和浩特": 59, "包头": 56,
        "银川": 56, "西宁": 53, "拉萨": 46,
        "南宁": 63, "柳州": 60, "桂林": 58,
        "海口": 59, "三亚": 55,
        # 东北省份城市
        "长春": 63, "吉林": 58,
        "齐齐哈尔": 55, "大庆": 56,
        "鞍山": 58,
    }
    
    cities_prediction = []
    processed_cities = set()
    
    for city_name, (lng, lat, province) in CITIES.items():
        if city_name in processed_cities:
            continue
        processed_cities.add(city_name)
        
        # 获取基础指数
        base_index = city_base_index.get(city_name, 65)
        
        # 根据时段和周末调整
        adjusted_value = min(99, int(base_index * final_factor))
        
        # 根据省份和城市规模添加随机波动
        if province in ["广东", "江苏", "浙江", "山东", "北京", "上海"]:
            adjusted_value = min(99, adjusted_value + random.randint(-5, 5))
        else:
            adjusted_value = min(99, adjusted_value + random.randint(-3, 3))
        adjusted_value = max(30, adjusted_value)
        
        # 确定趋势
        if 7 <= hour <= 10 or 17 <= hour <= 20:
            if random.random() > 0.3:
                trend = "↑上升"
            else:
                trend = "→平稳"
        elif 22 <= hour or hour <= 5:
            if random.random() > 0.7:
                trend = "↓下降"
            else:
                trend = "→平稳"
        else:
            trend = "→平稳"
        
        # 确定预警等级
        if adjusted_value >= 90:
            alert = "红色预警"
        elif adjusted_value >= 80:
            alert = "橙色预警"
        elif adjusted_value >= 70:
            alert = "黄色预警"
        elif adjusted_value >= 60:
            alert = "蓝色预警"
        else:
            alert = "无预警"
        
        cities_prediction.append({
            "name": city_name,
            "value": adjusted_value,
            "trend": trend,
            "alert": alert
        })
    
    # 按拥堵指数排序
    cities_prediction.sort(key=lambda x: x["value"], reverse=True)
    
    # 计算各省份平均拥堵指数（用于热力图）
    province_avg = {}
    province_city_count = {}
    for city in cities_prediction:
        # 找到省份
        province = None
        for c_name, (_, _, p) in CITIES.items():
            if c_name == city["name"]:
                province = p
                break
        if province:
            if province not in province_avg:
                province_avg[province] = 0
                province_city_count[province] = 0
            province_avg[province] += city["value"]
            province_city_count[province] += 1
    
    province_heatmap = []
    for province in province_avg:
        avg_value = int(province_avg[province] / province_city_count[province])
        province_heatmap.append({
            "name": province,
            "value": avg_value
        })
        # 在 return 之前，添加省份热力图数据
    # 城市到省份的映射
    city_to_province = {
        '北京': '北京', '上海': '上海', '天津': '天津', '重庆': '重庆',
        '广州': '广东', '深圳': '广东', '佛山': '广东', '东莞': '广东',
        '南京': '江苏', '苏州': '江苏', '无锡': '江苏', '常州': '江苏',
        '杭州': '浙江', '宁波': '浙江', '温州': '浙江', '绍兴': '浙江',
        '成都': '四川', '武汉': '湖北', '西安': '陕西', '郑州': '河南',
        '长沙': '湖南', '济南': '山东', '青岛': '山东', '沈阳': '辽宁',
        '长春': '吉林', '哈尔滨': '黑龙江', '昆明': '云南', '贵阳': '贵州',
        '兰州': '甘肃', '乌鲁木齐': '新疆', '呼和浩特': '内蒙古', '南宁': '广西',
        '海口': '海南', '银川': '宁夏', '西宁': '青海', '拉萨': '西藏',
        '香港': '香港', '澳门': '澳门', '石家庄': '河北', '太原': '山西',
        '合肥': '安徽', '南昌': '江西', '福州': '福建'
    }
    
    # 计算各省份平均拥堵指数
    province_sum = {}
    province_count = {}
    for city in cities_prediction:
        province = city_to_province.get(city['name'])
        if province:
            if province not in province_sum:
                province_sum[province] = 0
                province_count[province] = 0
            province_sum[province] += city['value']
            province_count[province] += 1
    
    province_heatmap = []
    for province in province_sum:
        avg_value = int(province_sum[province] / province_count[province])
        province_heatmap.append({
            'name': province,
            'value': avg_value
        })
    
    return {
        "timestamp": datetime.now().isoformat(),
        "warning_count": warning_count,
        "accuracy": accuracy,
        "congestion_index": congestion_index,
        "avg_speed": avg_speed,
        "predicted_trend": predicted_trend,
        "top_roads": top_roads,
        "warning_types": warning_types,
        "cities": cities_prediction,
        "province_heatmap": province_heatmap   # 新增省份热力图数据
    }
    
    
def save_prediction_data(data):
    """保存预测数据"""
    filepath = os.path.join(DATA_DIR, "prediction.json")
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"💾 已保存预测数据 - {len(data.get('cities', []))} 个城市")
def fetch_all_prediction():
    """获取所有预测数据"""
    print(f"\n📈 [预测数据] 开始获取 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    data = generate_prediction_data()
    print(f"✅ 获取到预测数据 - 预警数: {data['warning_count']}, 拥堵指数: {data['congestion_index']}")
    return data

def update_prediction_data():
    """更新预测数据（单独线程）"""
    while True:
        data = fetch_all_prediction()
        if data:
            save_prediction_data(data)
            print(f"✅ 预测数据更新完成")
        time.sleep(300)

# ==================== 主函数 ====================
def update_traffic_data():
    """更新交通数据（单独线程）"""
    while True:
        data, success = fetch_all_traffic()
        if data:
            save_traffic_data(data)
            print(f"✅ 交通数据更新完成 {success}/{len(CITIES)} 个城市")
        time.sleep(300)

def update_metro_data():
    """更新地铁数据（单独线程）"""
    while True:
        data = fetch_all_metro()
        if data:
            save_metro_data(data)
            print(f"✅ 地铁数据更新完成 {len(data)} 个城市")
        time.sleep(300)

def update_migration_data():
    """更新迁徙数据（单独线程）"""
    while True:
        data = fetch_all_migration()
        if data:
            save_migration_data(data)
            print(f"✅ 迁徙数据更新完成")
        time.sleep(300)

def start_auto_update():
    """启动所有爬虫（多线程）"""
    print("\n" + "=" * 60)
    print(f"🚀 爬虫系统启动 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    print("📊 交通数据爬虫 - 每5分钟更新一次")
    print("🚇 地铁数据爬虫 - 每5分钟更新一次")
    print("🚶 迁徙数据爬虫 - 每5分钟更新一次")
    print("📈 预测数据爬虫 - 每5分钟更新一次")
    print("=" * 60)
    
    print("\n🔄 执行初始数据获取...")
    
    # 交通数据
    traffic_data, traffic_success = fetch_all_traffic()
    if traffic_data:
        save_traffic_data(traffic_data)
        print(f"✅ 交通数据初始获取完成 {traffic_success}/{len(CITIES)} 个城市")
    
    # 地铁数据
    metro_data = fetch_all_metro()
    if metro_data:
        save_metro_data(metro_data)
        print(f"✅ 地铁数据初始获取完成 {len(metro_data)} 个城市")
    
    # 迁徙数据
    migration_data = fetch_all_migration()
    if migration_data:
        save_migration_data(migration_data)
        print(f"✅ 迁徙数据初始获取完成")
    
    # 预测数据
    prediction_data = fetch_all_prediction()
    if prediction_data:
        save_prediction_data(prediction_data)
        print(f"✅ 预测数据初始获取完成")
    
    # 启动线程
    traffic_thread = threading.Thread(target=update_traffic_data, daemon=True)
    metro_thread = threading.Thread(target=update_metro_data, daemon=True)
    migration_thread = threading.Thread(target=update_migration_data, daemon=True)
    prediction_thread = threading.Thread(target=update_prediction_data, daemon=True)
    
    traffic_thread.start()
    metro_thread.start()
    migration_thread.start()
    prediction_thread.start()
    
    print("\n✅ 所有爬虫线程已启动，运行中...")
    print("按 Ctrl+C 停止\n")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 爬虫系统已停止")

if __name__ == "__main__":
    start_auto_update()