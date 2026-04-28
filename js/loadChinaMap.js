// ==================== 中国地图加载脚本 ====================
// AI辅助生成：DeepSeek-R1-0528, 2026-03-16
// 百度/高德地图API接入 - 修复地图异步加载与初始化问题
// 使用阿里云 DataV 的 GeoJSON 数据
(function() {
    console.log('开始加载中国地图...');
    
    // 标记地图是否已加载
    window.chinaMapLoaded = false;
    window.chinaMapCallbacks = [];

    function notifyChinaMapLoaded(source) {
        console.log('中国地图注册成功' + (source ? '(' + source + ')' : ''));
        window.chinaMapLoaded = true;

        for (var i = 0; i < window.chinaMapCallbacks.length; i++) {
            window.chinaMapCallbacks[i]();
        }
        window.chinaMapCallbacks = [];

        var event = new CustomEvent('chinaMapLoaded');
        window.dispatchEvent(event);
    }
    
    // 注册地图的函数
    function registerChinaMap(geoJson) {
        if (typeof echarts === 'undefined') {
            console.error('ECharts 未加载');
            return;
        }
        
        // 处理阿里云返回的数据格式
        var features = geoJson.features;
        if (!features) {
            console.error('地图数据格式错误');
            return;
        }
        
        // 注册中国地图
        echarts.registerMap('china', geoJson);
        notifyChinaMapLoaded();
    }
    
    // 等待 ECharts 加载完成
    function waitForECharts() {
        if (typeof echarts !== 'undefined') {
            loadMapData();
        } else {
            setTimeout(waitForECharts, 100);
        }
    }
    
    // 加载地图数据
    function loadMapData() {
        loadLocalChinaMap();
    }

    function loadRemoteMapData() {
        // 中国地图 GeoJSON 数据 URL
        var chinaGeoJsonUrl = 'https://geo.datav.aliyun.com/areas_v3/bound/100000_full.json';
        
        fetch(chinaGeoJsonUrl)
            .then(function(response) {
                if (!response.ok) {
                    throw new Error('HTTP error! status: ' + response.status);
                }
                return response.json();
            })
            .then(function(geoJson) {
                registerChinaMap(geoJson);
            })
            .catch(function(error) {
                console.error('加载地图数据失败:', error);
                loadSimpleMap();
            });
    }

    function loadLocalChinaMap() {
        var script = document.createElement('script');
        script.src = 'js/china.js';
        script.onload = function() {
            if (echarts.getMap && echarts.getMap('china')) {
                notifyChinaMapLoaded('本地');
            } else {
                loadRemoteMapData();
            }
        };
        script.onerror = function() {
            loadRemoteMapData();
        };
        document.head.appendChild(script);
    }
    
    // 备用：使用简化的地图数据
    function loadSimpleMap() {
        var simpleMapUrl = 'https://unpkg.com/echarts-map@1.0.0/map/js/china.js';
        var script = document.createElement('script');
        script.src = simpleMapUrl;
        script.onload = function() {
            if (typeof chinaMap !== 'undefined') {
                echarts.registerMap('china', chinaMap);
                notifyChinaMapLoaded('备用');
            }
        };
        script.onerror = function() {
            console.error('所有地图加载方式都失败');
        };
        document.head.appendChild(script);
    }
    
    // 提供等待地图加载完成的函数
    window.waitForChinaMap = function(callback) {
        if (window.chinaMapLoaded) {
            callback();
        } else {
            window.chinaMapCallbacks.push(callback);
        }
    };
    
    waitForECharts();
})();
