---
design_system: "Optical Liquid Glass + Anti-AI-Slop Editorial (Apple WWDC-Inspired)"
target: "数据库缓冲池页面置换机制：LRU 与 LFU 交互演示平台"
tokens:
  light:
    bg_page: "#E7EEF7"
    lg_panel_hi: "rgba(255, 255, 255, 0.72)"
    lg_panel_lo: "rgba(255, 255, 255, 0.48)"
    lg_capsule_hi: "rgba(255, 255, 255, 0.82)"
    lg_capsule_lo: "rgba(255, 255, 255, 0.56)"
    lg_recessed: "rgba(213, 224, 240, 0.42)"
    text_main: "#14181F"
    text_sub: "#444E5E"
    text_muted: "#6B768A"
    accent_main: "#1B64F2"
    lfu_main: "#0E7A53"
    warn_main: "#B45309"
    danger_main: "#C81E3A"
    zombie_main: "#6D28D9"
  dark:
    bg_page: "#070B12"
    lg_panel_hi: "rgba(28, 36, 52, 0.64)"
    lg_panel_lo: "rgba(18, 24, 36, 0.48)"
    lg_capsule_hi: "rgba(34, 44, 64, 0.72)"
    lg_capsule_lo: "rgba(20, 27, 40, 0.54)"
    lg_recessed: "rgba(7, 11, 18, 0.54)"
    text_main: "#F2F5FA"
    text_sub: "#B5C0D2"
    text_muted: "#808FA6"
    accent_main: "#6AA9FF"
    lfu_main: "#4ADEA8"
    warn_main: "#FBBF24"
    danger_main: "#FB7185"
    zombie_main: "#B794F4"
---

# DESIGN.md — 光学液态玻璃与去 AI 味编辑排版规范

## 1. Visual Theme & Atmosphere
结合 **Apple Liquid Glass 光学物理通透感** 与 **去 AI 味编辑级排版（Hallmark 纪律）**：背后铺设克制的景深光带与极淡工程字标，使前景液态玻璃产生真实的柔和折射与菲涅尔镜面高光；同时杜绝廉价霓虹流光、光标粒子、3 列对称彩条卡片、嵌套外壳套娃及彩色药丸堆砌。

## 2. Material Hierarchy（三层光学材质分化）
- **Floating Glass Capsule（悬浮顶栏与播控胶囊）**：`backdrop-filter: blur(32px) saturate(200%)` + 135° 双层菲涅尔镜面边（顶/左亮边 + 底/右微折射边）。
- **Thick Optical Panel（核心演示与介绍面板）**：`backdrop-filter: blur(24px) saturate(185%)` + 顶部曲面反光薄层 + 接地柔和影，直接悬浮在光学景深画布上（无外层套娃容器）。
- **Recessed Glass Channel（请求流与 SVG 拓扑凹槽）**：半透明负深度内凹玻璃槽（`--recess-inner-shadow`），与凸起晶砖槽位形成鲜明正负深度反差。

## 3. Anti-AI-Slop Rules（去 AI 味硬纪律）
- **无卡片套卡片**：去掉外层大灰壳与重复嵌套边框，模块内部用发丝线与留白分层。
- **无 3 列彩条卡片**：介绍页采用非对称编辑双栏布局（左侧核心宣言与机制，右侧发丝线分隔的优势/短板）。
- **无药丸堆砌与装饰编号**：取消顶栏 `01/02/03` 编号，模块头部改为干净的等宽排版指标标尺（`当前 P5 · 命中 37.5%`）。
- **无 `border-top/left: 3px solid` 模板彩条**，无 `transition: all`，无光标粒子。
