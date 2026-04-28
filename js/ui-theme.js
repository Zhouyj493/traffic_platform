/* ============================================================
 *  智慧城市交通全域运行态势 · UI 主题增强模块
 *  - 背景粒子画布
 *  - ECharts 暗色主题注册
 *  - 面板四角装饰自动注入
 *  - 鼠标跟随光晕
 *  - 数字滚动入场动画
 *  - 顶部 HUD 装饰元素
 *
 *  必须在 echarts.min.js 之后加载，但在页面具体 JS 之前加载。
 * ============================================================ */
(function () {
    'use strict';

    /* ---------- 0. 常量 ---------- */
    var COLOR = {
        primary: '#00e5ff',
        secondary: '#4a9eff',
        magenta: '#ff2d6f',
        gold: '#ffb800',
        green: '#00ff9f',
        violet: '#8a5bff',
        warn: '#ff8a3d',
        muted: '#5a85a8'
    };

    var THEME_NAME = 'cyberHud';

    /* ---------- 1. ECharts 主题注册 ---------- */
    function registerEchartsTheme() {
        if (typeof echarts === 'undefined') return false;

        var theme = {
            color: [
                '#00e5ff', '#4a9eff', '#ffb800', '#00ff9f',
                '#ff2d6f', '#8a5bff', '#ff8a3d', '#76d4ff'
            ],
            backgroundColor: 'transparent',
            textStyle: {
                fontFamily: 'PingFang SC, HarmonyOS Sans SC, "Microsoft YaHei", system-ui, sans-serif',
                color: '#cfe6ff'
            },
            title: {
                textStyle: {
                    color: '#e6f4ff',
                    fontWeight: '600',
                    fontSize: 14
                },
                subtextStyle: { color: '#8cb5d9' }
            },
            line: {
                itemStyle: { borderWidth: 2 },
                lineStyle: { width: 2 },
                symbolSize: 6,
                symbol: 'circle',
                smooth: true
            },
            radar: {
                itemStyle: { borderWidth: 2 },
                lineStyle: { width: 2 },
                symbol: 'circle'
            },
            bar: { itemStyle: { barBorderWidth: 0, barBorderColor: '#102240' } },
            pie: { itemStyle: { borderWidth: 0, borderColor: '#102240' } },
            scatter: { itemStyle: { borderWidth: 0, borderColor: '#102240' } },
            boxplot: { itemStyle: { borderWidth: 0, borderColor: '#102240' } },
            parallel: { itemStyle: { borderWidth: 0, borderColor: '#102240' } },
            sankey: { itemStyle: { borderWidth: 0, borderColor: '#102240' } },
            funnel: { itemStyle: { borderWidth: 0, borderColor: '#102240' } },
            gauge: { itemStyle: { borderWidth: 0, borderColor: '#102240' } },
            candlestick: {
                itemStyle: {
                    color: '#ff2d6f', color0: '#00ff9f',
                    borderColor: '#ff2d6f', borderColor0: '#00ff9f',
                    borderWidth: 1
                }
            },
            graph: {
                itemStyle: { borderWidth: 0, borderColor: '#102240' },
                lineStyle: { width: 1, color: 'rgba(0, 229, 255, 0.4)' },
                symbolSize: 6,
                symbol: 'circle',
                smooth: true,
                color: ['#00e5ff', '#4a9eff', '#ffb800', '#00ff9f', '#ff2d6f', '#8a5bff'],
                label: { color: '#e6f4ff' }
            },
            map: {
                itemStyle: { areaColor: 'rgba(15, 35, 80, 0.55)', borderColor: 'rgba(0, 229, 255, 0.35)', borderWidth: 0.6 },
                emphasis: { itemStyle: { areaColor: 'rgba(0, 229, 255, 0.18)' }, label: { color: '#00e5ff' } },
                label: { color: 'rgba(230, 244, 255, 0.55)' }
            },
            geo: {
                itemStyle: { areaColor: 'rgba(15, 35, 80, 0.55)', borderColor: 'rgba(0, 229, 255, 0.35)', borderWidth: 0.6 },
                emphasis: { itemStyle: { areaColor: 'rgba(0, 229, 255, 0.18)' }, label: { color: '#00e5ff' } },
                label: { color: 'rgba(230, 244, 255, 0.55)' }
            },
            categoryAxis: {
                axisLine: { show: true, lineStyle: { color: 'rgba(0, 229, 255, 0.35)' } },
                axisTick: { show: true, lineStyle: { color: 'rgba(0, 229, 255, 0.35)' } },
                axisLabel: { show: true, color: '#8cb5d9', fontSize: 11 },
                splitLine: { show: false, lineStyle: { color: ['rgba(0, 229, 255, 0.08)'], type: 'dashed' } },
                splitArea: { show: false }
            },
            valueAxis: {
                axisLine: { show: false, lineStyle: { color: 'rgba(0, 229, 255, 0.20)' } },
                axisTick: { show: false, lineStyle: { color: 'rgba(0, 229, 255, 0.20)' } },
                axisLabel: { show: true, color: '#8cb5d9', fontSize: 11 },
                splitLine: { show: true, lineStyle: { color: ['rgba(0, 229, 255, 0.10)'], type: 'dashed' } },
                splitArea: { show: false }
            },
            logAxis: { axisLine: { show: false }, axisTick: { show: false }, axisLabel: { color: '#8cb5d9' }, splitLine: { lineStyle: { color: 'rgba(0,229,255,0.10)', type: 'dashed' } } },
            timeAxis: { axisLine: { show: false }, axisTick: { show: false }, axisLabel: { color: '#8cb5d9' }, splitLine: { lineStyle: { color: 'rgba(0,229,255,0.10)', type: 'dashed' } } },
            toolbox: {
                iconStyle: { borderColor: '#8cb5d9' },
                emphasis: { iconStyle: { borderColor: '#00e5ff' } }
            },
            legend: {
                textStyle: { color: '#cfe6ff', fontSize: 11 },
                itemWidth: 14,
                itemHeight: 10,
                icon: 'roundRect'
            },
            tooltip: {
                backgroundColor: 'rgba(5, 15, 40, 0.92)',
                borderColor: 'rgba(0, 229, 255, 0.55)',
                borderWidth: 1,
                padding: [8, 12],
                textStyle: { color: '#e6f4ff', fontSize: 12 },
                extraCssText: 'box-shadow: 0 0 24px rgba(0, 229, 255, 0.25); backdrop-filter: blur(6px); border-radius: 6px;',
                axisPointer: {
                    lineStyle: { color: '#00e5ff', width: 1, type: 'dashed' },
                    crossStyle: { color: '#00e5ff', width: 1, type: 'dashed' },
                    shadowStyle: { color: 'rgba(0, 229, 255, 0.08)' }
                }
            },
            timeline: {
                lineStyle: { color: 'rgba(0, 229, 255, 0.4)', width: 1 },
                itemStyle: { color: '#00e5ff', borderWidth: 1 },
                controlStyle: { color: '#00e5ff', borderColor: '#00e5ff', borderWidth: 0.5 },
                checkpointStyle: { color: '#00e5ff', borderColor: 'rgba(0, 229, 255, 0.5)' },
                label: { color: '#8cb5d9' },
                emphasis: {
                    itemStyle: { color: '#00e5ff' },
                    controlStyle: { color: '#00e5ff', borderColor: '#00e5ff', borderWidth: 0.5 },
                    label: { color: '#e6f4ff' }
                }
            },
            visualMap: {
                color: ['#ff2d6f', '#ffb800', '#00ff9f', '#00e5ff', '#4a9eff'],
                textStyle: { color: '#cfe6ff' }
            },
            dataZoom: {
                backgroundColor: 'rgba(5, 15, 40, 0.5)',
                dataBackgroundColor: 'rgba(0, 229, 255, 0.15)',
                fillerColor: 'rgba(0, 229, 255, 0.18)',
                handleColor: '#00e5ff',
                handleSize: '100%',
                textStyle: { color: '#cfe6ff' }
            },
            markPoint: {
                label: { color: '#e6f4ff' },
                emphasis: { label: { color: '#fff' } }
            }
        };

        echarts.registerTheme(THEME_NAME, theme);
        return true;
    }

    /* ---------- 2. 自动包装 echarts.init ----------
     *  双重作用：
     *  1) 让所有页面 echarts.init(dom) 自动应用 cyberHud 主题，无需改原有 JS
     *  2) 给每个 chart 实例的 resize() 套 rAF 节流：缩放时每页有 4-6 张图表，
     *     原代码在每次 window resize 立即顺序调用 chart.resize() — zoom 期间
     *     轻易飙到 200+ 次/秒。节流后同一帧内多次调用合并为一次。
     */
    function patchEchartsInit() {
        if (typeof echarts === 'undefined') return;
        if (echarts.__cyberHudPatched) return;
        // 全局 chart 实例注册表（busy 探测用）
        if (!window.__cyberHudCharts) window.__cyberHudCharts = [];
        var registry = window.__cyberHudCharts;

        var origInit = echarts.init;
        echarts.init = function (dom, theme, opts) {
            if (theme === undefined || theme === null || theme === '') {
                theme = THEME_NAME;
            }
            var chart = origInit.call(this, dom, theme, opts);

            // 注册到 registry
            try { registry.push(chart); } catch (e) { /* */ }

            // 包装 dispose，取消注册
            try {
                var origDispose = chart.dispose ? chart.dispose.bind(chart) : null;
                chart.dispose = function () {
                    var idx = registry.indexOf(chart);
                    if (idx >= 0) registry.splice(idx, 1);
                    if (origDispose) return origDispose();
                };
            } catch (e) { /* */ }

            // 包装 resize：
            //  - 普通调用：rAF 节流（一帧合并一次）
            //  - zoom 期间（html.is-resizing）：debounce 220ms 等结束才重布局
            try {
                var origResize = chart.resize.bind(chart);
                var pending = false;
                var debounceTimer = 0;
                var lastArgs = null;
                chart.resize = function () {
                    lastArgs = arguments;
                    var resizing = document.documentElement.classList.contains('is-resizing');
                    if (resizing) {
                        clearTimeout(debounceTimer);
                        debounceTimer = setTimeout(function () {
                            try { origResize.apply(null, lastArgs || []); }
                            catch (e) { /* swallow */ }
                        }, 220);
                        return;
                    }
                    if (pending) return;
                    pending = true;
                    requestAnimationFrame(function () {
                        pending = false;
                        try { origResize.apply(null, lastArgs || []); }
                        catch (e) { /* swallow */ }
                    });
                };
            } catch (e) { /* 旧版本 echarts 兜底 */ }

            return chart;
        };
        echarts.__cyberHudPatched = true;
    }

    /* ---------- 3. 背景粒子画布（高性能） ----------
     *  优化点：
     *  - 预渲染粒子为离屏精子 (drawImage 代替每帧 createRadialGradient)
     *  - 调低密度：P=35 / S=60 / link=110
     *  - resize 防抖 200ms，期间冻结画布并 在 <html> 加 .is-resizing，
     *    CSS 在该状态下隐藏 canvas 并暂停所有装饰动画
     *  - document.hidden 时不 排下一帧
     *  - 连线 O(N²) 距离计算使用平方比较，平均布局中严重提速
     */
    function setupBackgroundCanvas() {
        if (document.getElementById('bg-canvas')) return;
        if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
            return; // 尊重用户偏好
        }

        var canvas = document.createElement('canvas');
        canvas.id = 'bg-canvas';
        document.body.insertBefore(canvas, document.body.firstChild);
        var ctx = canvas.getContext('2d', { alpha: true });

        var dpr = Math.min(window.devicePixelRatio || 1, 1.5); // DPR 封顶 1.5，避免超大画布
        var W = 0, H = 0;
        var particles = [];
        var stars = [];
        var P_COUNT = 35;
        var S_COUNT = 60;
        var MAX_LINK = 110;
        var MAX_LINK_SQ = MAX_LINK * MAX_LINK;

        // 预渲染粒子精子（仅生成 1 次）
        var sprite = document.createElement('canvas');
        var SPR = 24;
        sprite.width = SPR;
        sprite.height = SPR;
        var sctx = sprite.getContext('2d');
        var grad = sctx.createRadialGradient(SPR / 2, SPR / 2, 0, SPR / 2, SPR / 2, SPR / 2);
        grad.addColorStop(0, 'rgba(0, 229, 255, 0.85)');
        grad.addColorStop(0.5, 'rgba(0, 229, 255, 0.20)');
        grad.addColorStop(1, 'rgba(0, 229, 255, 0)');
        sctx.fillStyle = grad;
        sctx.fillRect(0, 0, SPR, SPR);

        // 预渲染星点精子
        var starSprite = document.createElement('canvas');
        var SSPR = 6;
        starSprite.width = SSPR;
        starSprite.height = SSPR;
        var ssctx = starSprite.getContext('2d');
        var sgrad = ssctx.createRadialGradient(SSPR / 2, SSPR / 2, 0, SSPR / 2, SSPR / 2, SSPR / 2);
        sgrad.addColorStop(0, 'rgba(200, 230, 255, 1)');
        sgrad.addColorStop(1, 'rgba(200, 230, 255, 0)');
        ssctx.fillStyle = sgrad;
        ssctx.fillRect(0, 0, SSPR, SSPR);

        function resize() {
            W = window.innerWidth;
            H = window.innerHeight;
            canvas.width = Math.floor(W * dpr);
            canvas.height = Math.floor(H * dpr);
            canvas.style.width = W + 'px';
            canvas.style.height = H + 'px';
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        }

        function spawnParticles() {
            particles.length = 0;
            for (var i = 0; i < P_COUNT; i++) {
                particles.push({
                    x: Math.random() * W,
                    y: Math.random() * H,
                    vx: (Math.random() - 0.5) * 0.22,
                    vy: (Math.random() - 0.5) * 0.22,
                    r: Math.random() * 1.6 + 0.6,
                    a: Math.random() * 0.5 + 0.4
                });
            }
            stars.length = 0;
            for (var j = 0; j < S_COUNT; j++) {
                stars.push({
                    x: Math.random() * W,
                    y: Math.random() * H,
                    r: Math.random() * 0.8 + 0.3,
                    base: Math.random() * 0.4 + 0.25,
                    phase: Math.random() * Math.PI * 2,
                    speed: Math.random() * 0.5 + 0.3
                });
            }
        }

        var paused = false;
        var rafId = 0;

        function step(ts) {
            // 双重检查：隐藏、缩放、当用户与图表交互时跳过绘制
            if (paused) { rafId = requestAnimationFrame(step); return; }
            var html = document.documentElement;
            if (html && html.classList &&
                (html.classList.contains('is-resizing') ||
                    html.classList.contains('is-chart-busy'))) {
                rafId = requestAnimationFrame(step);
                return;
            }
            ctx.clearRect(0, 0, W, H);

            // 闪烁星点
            var t = ts * 0.001;
            for (var s = 0; s < stars.length; s++) {
                var st = stars[s];
                var alpha = st.base + Math.sin(t * st.speed + st.phase) * 0.22;
                if (alpha < 0.05) alpha = 0.05;
                var ssz = st.r * 4;
                ctx.globalAlpha = alpha;
                ctx.drawImage(starSprite, st.x - ssz / 2, st.y - ssz / 2, ssz, ssz);
            }
            ctx.globalAlpha = 1;

            // 移动粒子
            for (var i = 0; i < particles.length; i++) {
                var p = particles[i];
                p.x += p.vx;
                p.y += p.vy;
                if (p.x < -10) p.x = W + 10;
                else if (p.x > W + 10) p.x = -10;
                if (p.y < -10) p.y = H + 10;
                else if (p.y > H + 10) p.y = -10;
            }

            // 连线——使用平方比较，避免万次 sqrt
            ctx.strokeStyle = 'rgba(0, 229, 255, 0.18)';
            ctx.lineWidth = 0.6;
            for (var a = 0; a < particles.length; a++) {
                var pa = particles[a];
                for (var b = a + 1; b < particles.length; b++) {
                    var pb = particles[b];
                    var dx = pa.x - pb.x;
                    var dy = pa.y - pb.y;
                    var d2 = dx * dx + dy * dy;
                    if (d2 < MAX_LINK_SQ) {
                        var lineA = (1 - d2 / MAX_LINK_SQ) * 0.18;
                        ctx.globalAlpha = lineA;
                        ctx.beginPath();
                        ctx.moveTo(pa.x, pa.y);
                        ctx.lineTo(pb.x, pb.y);
                        ctx.stroke();
                    }
                }
            }
            ctx.globalAlpha = 1;

            // 粒子本体：drawImage 预渲染精子
            for (var k = 0; k < particles.length; k++) {
                var pk = particles[k];
                var sz = pk.r * 8;
                ctx.globalAlpha = pk.a;
                ctx.drawImage(sprite, pk.x - sz / 2, pk.y - sz / 2, sz, sz);
            }
            ctx.globalAlpha = 1;

            rafId = requestAnimationFrame(step);
        }

        // 启动
        resize();
        spawnParticles();
        rafId = requestAnimationFrame(step);

        // resize 期间暂停画布；is-resizing 类由 bootstrap 中的全局监听器统一管理
        var resizeTimer = 0;
        window.addEventListener('resize', function () {
            paused = true;
            clearTimeout(resizeTimer);
            resizeTimer = setTimeout(function () {
                resize();
                spawnParticles();
                paused = false;
            }, 240);
        }, { passive: true });

        // 切换 tab 暂停
        document.addEventListener('visibilitychange', function () {
            paused = document.hidden;
        });
    }

    /* ---------- 4. 自动给所有 .panel 注入装饰角标 ---------- */
    function injectPanelCorners(root) {
        var panels = (root || document).querySelectorAll('.panel');
        for (var i = 0; i < panels.length; i++) {
            var p = panels[i];
            if (p.querySelector(':scope > .corner-tl')) continue;
            var frag = document.createDocumentFragment();
            ['tl', 'tr', 'bl', 'br'].forEach(function (k) {
                var c = document.createElement('span');
                c.className = 'corner-' + k;
                frag.appendChild(c);
            });
            p.appendChild(frag);
        }
    }

    /* ---------- 5. 鼠标跟随光晕—已移除 ----------
     *  原实现在每个 mousemove 对所有 .panel 调 getBoundingClientRect，
     *  面板多时 reflow 开销极大。现在完全交给 CSS：
     *  .panel:hover::after 使用固定中心的径向渐变，费用几乎为 0。 */
    function setupMouseGlow() { /* no-op (代码保留以充当接口 stub) */ }

    /* ---------- 5b. 图表繁忙探测（核心性能修复）----------
     *  解决"地图缩放时 0.x FPS"的关键。原因：
     *  1) 我的背景粒子 canvas 持续 60fps 跑，跟地图 canvas 抢 GPU 合成器
     *  2) ECharts 中的 effect: { show: true } 让 lines 系列持续在 rAF 中
     *     渲染移动的箭头/圆点，地图 zoom 期间也照跑
     *  3) shadowBlur 节点、CSS pulse 动画也在烧 paint cycles
     *
     *  策略：监听 .panel 内的 wheel / drag，进入"繁忙"状态时：
     *    - 暂停 bg canvas（CSS + JS 双保险）
     *    - 暂停每个 chart._zr.animation（干掉 effect rAF 循环）
     *    - CSS 暂停所有装饰动画
     *  用户停止交互 350ms 后自动恢复。
     */
    function setupChartBusyDetection() {
        var html = document.documentElement;
        var busyTimer = 0;
        var pointerActive = false;
        var pausedCharts = [];

        function chartFromTarget(target) {
            try {
                if (!target || !target.closest || typeof echarts === 'undefined') return null;
                var chartDom = target.closest('.chart, .wave-chart');
                return chartDom ? echarts.getInstanceByDom(chartDom) : null;
            } catch (e) {
                return null;
            }
        }

        // 只暂停当前交互图表中原本开启的 lines effect，避免滚轮时反复改全页图表配置。
        function pauseChart(c) {
            try {
                if (!c || c.__cyberPaused) return;
                var opt = c.getOption && c.getOption();
                if (!opt || !opt.series) return;

                var hasEffect = false;
                var originalEffects = [];
                var seriesPatch = [];
                for (var j = 0; j < opt.series.length; j++) {
                    var s = opt.series[j];
                    var wasOn = !!(s && s.effect && s.effect.show);
                    originalEffects.push(wasOn);
                    if (wasOn) {
                        seriesPatch.push({ effect: { show: false } });
                        hasEffect = true;
                    } else {
                        seriesPatch.push({});
                    }
                }
                if (!hasEffect) return;

                c.__cyberPaused = true;
                c.__cyberOriginalEffects = originalEffects;
                pausedCharts.push(c);
                c.setOption({ series: seriesPatch }, { lazyUpdate: true });
            } catch (e) { /* swallow */ }
        }

        function resumePausedCharts() {
            while (pausedCharts.length) {
                try {
                    var c = pausedCharts.pop();
                    if (!c || !c.__cyberPaused) continue;
                    var originalEffects = c.__cyberOriginalEffects || [];
                    var seriesPatch = [];
                    for (var j = 0; j < originalEffects.length; j++) {
                        seriesPatch.push(originalEffects[j] ? { effect: { show: true } } : {});
                    }
                    c.setOption({ series: seriesPatch }, { lazyUpdate: true });
                    c.__cyberOriginalEffects = null;
                    c.__cyberPaused = false;
                } catch (e) { /* swallow */ }
            }
        }

        function setBusy(target) {
            if (!html.classList.contains('is-chart-busy')) {
                html.classList.add('is-chart-busy');
            }
            pauseChart(chartFromTarget(target));
            clearTimeout(busyTimer);
            busyTimer = setTimeout(function () {
                html.classList.remove('is-chart-busy');
                resumePausedCharts();
            }, 350);
        }

        function isInsidePanel(target) {
            return !!(target && target.closest && target.closest('.panel'));
        }

        // 滚轮在面板内 = 通常是地图 zoom
        document.addEventListener('wheel', function (e) {
            if (isInsidePanel(e.target)) setBusy(e.target);
        }, { passive: true, capture: true });

        // 拖拽在面板内 = 通常是地图 pan
        document.addEventListener('pointerdown', function (e) {
            if (isInsidePanel(e.target)) {
                pointerActive = true;
                setBusy(e.target);
            }
        }, { passive: true, capture: true });

        document.addEventListener('pointermove', function (e) {
            if (pointerActive) setBusy(e.target);
        }, { passive: true, capture: true });

        function clearPointer() { pointerActive = false; }
        document.addEventListener('pointerup', clearPointer, { passive: true, capture: true });
        document.addEventListener('pointercancel', clearPointer, { passive: true, capture: true });
        document.addEventListener('pointerleave', clearPointer, { passive: true, capture: true });
    }

    /* ---------- 6. 数字 count-up 动画 ---------- */
    /**
     * 解析 .num 文本，分离 数字 / 后缀（如"%、km/h、万、min"等）
     * 然后将数字部分用动画从 0 滚到目标。
     * 仅在元素首次进入视口或文字变化时触发。
     */
    function animateNumber(elem, durationMs) {
        durationMs = durationMs || 1200;
        var raw = (elem.textContent || '').trim();
        // 识别数字（含小数点）
        var match = raw.match(/^([+-]?\d+(?:\.\d+)?)(.*)$/);
        if (!match) return;
        var target = parseFloat(match[1]);
        var suffix = match[2] || '';
        if (isNaN(target)) return;

        // 标记，避免重复
        if (elem.__lastValue === target) return;
        elem.__lastValue = target;

        var decimals = (match[1].split('.')[1] || '').length;
        var start = performance.now();
        var startVal = 0;

        function tick(now) {
            var t = Math.min(1, (now - start) / durationMs);
            // ease-out cubic
            var ease = 1 - Math.pow(1 - t, 3);
            var cur = startVal + (target - startVal) * ease;
            elem.textContent = cur.toFixed(decimals) + suffix;
            if (t < 1) requestAnimationFrame(tick);
            else elem.textContent = target.toFixed(decimals) + suffix;
        }
        requestAnimationFrame(tick);
    }

    function setupNumberAnimations() {
        var nums = document.querySelectorAll('.index-info .num');
        // 首帧入场
        var io = ('IntersectionObserver' in window) ? new IntersectionObserver(function (entries) {
            entries.forEach(function (en) {
                if (en.isIntersecting) {
                    animateNumber(en.target, 1400);
                    io.unobserve(en.target);
                }
            });
        }, { threshold: 0.3 }) : null;

        nums.forEach(function (n) {
            if (io) io.observe(n);
            else animateNumber(n, 1400);
        });

        // 监听后续文本变化——只用 1 个位于 .index-info 容器上的父观察者
        var indexBlocks = document.querySelectorAll('.index-info');
        if (!indexBlocks.length) return;
        var moObs = new MutationObserver(function (recs) {
            for (var i = 0; i < recs.length; i++) {
                var r = recs[i];
                var el = r.target.nodeType === 3 ? r.target.parentNode : r.target;
                if (el && el.classList && el.classList.contains('num')) {
                    animateNumber(el, 700);
                }
            }
        });
        indexBlocks.forEach(function (root) {
            moObs.observe(root, { childList: true, characterData: true, subtree: true });
        });
    }

    /* ---------- 7. 顶部装饰 SVG（可选 logo + HUD 帧角） ---------- */
    function injectHudDecor() {
        // 顶部页面四角的细线装饰
        if (document.getElementById('hud-frame')) return;
        var frame = document.createElement('div');
        frame.id = 'hud-frame';
        frame.style.cssText = 'position:fixed;inset:0;pointer-events:none;z-index:1;';
        frame.innerHTML = [
            '<span style="position:absolute;top:6px;left:6px;width:24px;height:24px;border-top:1px solid rgba(0,229,255,0.7);border-left:1px solid rgba(0,229,255,0.7);"></span>',
            '<span style="position:absolute;top:6px;right:6px;width:24px;height:24px;border-top:1px solid rgba(0,229,255,0.7);border-right:1px solid rgba(0,229,255,0.7);"></span>',
            '<span style="position:absolute;bottom:6px;left:6px;width:24px;height:24px;border-bottom:1px solid rgba(0,229,255,0.7);border-left:1px solid rgba(0,229,255,0.7);"></span>',
            '<span style="position:absolute;bottom:6px;right:6px;width:24px;height:24px;border-bottom:1px solid rgba(0,229,255,0.7);border-right:1px solid rgba(0,229,255,0.7);"></span>'
        ].join('');
        document.body.appendChild(frame);
    }

    /* ---------- 8. 时间显示美化（如果页面已经有 #realTime） ---------- */
    function enhanceClock() {
        var el = document.getElementById('realTime');
        if (!el) return;
        // 让时间样式适配 .header .time 的 ::before 圆点
        var refresh = function () {
            var d = new Date();
            var pad = function (n) { return String(n).padStart(2, '0'); };
            var weekDay = ['周日', '周一', '周二', '周三', '周四', '周五', '周六'][d.getDay()];
            var s = d.getFullYear() + '/' + pad(d.getMonth() + 1) + '/' + pad(d.getDate())
                + ' ' + weekDay + ' '
                + pad(d.getHours()) + ':' + pad(d.getMinutes()) + ':' + pad(d.getSeconds());
            el.textContent = s;
        };
        refresh();
        setInterval(refresh, 1000);
    }

    /* ---------- 9. 暴露给外部使用的 API ---------- */
    window.UITheme = {
        animateNumber: animateNumber,
        registerEchartsTheme: registerEchartsTheme,
        themeName: THEME_NAME,
        colors: COLOR
    };

    /* ---------- 10. 启动 ---------- */
    /* 立即在脚本加载时（不等 DOMContentLoaded）登记 is-resizing 状态机：
       这必须比页面 JS 的 window.resize 监听器更早注册，否则缩放风暴的第一帧
       会绕过 chart.resize 的 debounce 路径。 */
    function setupResizeStateImmediately() {
        if (window.__cyberHudResizeStateInstalled) return;
        window.__cyberHudResizeStateInstalled = true;
        var rzTimer = 0;
        window.addEventListener('resize', function () {
            var html = document.documentElement;
            if (html) html.classList.add('is-resizing');
            clearTimeout(rzTimer);
            rzTimer = setTimeout(function () {
                if (html) html.classList.remove('is-resizing');
            }, 220);
        }, { passive: true, capture: true });
    }

    function bootstrap() {
        try { registerEchartsTheme(); } catch (e) { console.warn('[UITheme] registerTheme', e); }
        try { patchEchartsInit(); } catch (e) { console.warn('[UITheme] patchInit', e); }
        try { setupResizeStateImmediately(); } catch (e) { console.warn('[UITheme] resizeState', e); }

        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', onReady);
        } else {
            onReady();
        }
    }

    function onReady() {
        try { setupBackgroundCanvas(); } catch (e) { console.warn('[UITheme] bgCanvas', e); }
        try { injectHudDecor(); } catch (e) { console.warn('[UITheme] hudDecor', e); }
        try { injectPanelCorners(); } catch (e) { console.warn('[UITheme] corners', e); }
        try { enhanceClock(); } catch (e) { console.warn('[UITheme] clock', e); }
        try { setupChartBusyDetection(); } catch (e) { console.warn('[UITheme] chartBusy', e); }

        // 数字动画稍后启动，给业务 JS 一些时间填入真实值
        setTimeout(function () {
            try { setupNumberAnimations(); } catch (e) { console.warn('[UITheme] numbers', e); }
        }, 600);

        // 监听面板增加：作用域限于 .mainbox，且不启用 subtree（减少回调频率）
        var mainbox = document.querySelector('.mainbox');
        if (mainbox) {
            var observer = new MutationObserver(function () { injectPanelCorners(mainbox); });
            observer.observe(mainbox, { childList: true, subtree: false });
        }
    }

    bootstrap();
})();
