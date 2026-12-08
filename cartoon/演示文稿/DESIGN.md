---
design_system: "Gemini Warm Off-White + Soft Sky-Blue Glow (tech-orator canonical reference)"
target: "数据库缓冲池页面置换机制：LRU 与 LFU 交互演示平台"
tokens:
  light:
    bg_page: "#FAF9F6"
    bg_shell: "#F0F4F9"
    surface_card: "#FFFFFF"
    surface_elevated: "#FFFFFF"
    surface_recessed: "#EEF3FA"
    surface_blur: "rgba(255, 255, 255, 0.80)"
    border_subtle: "#E3E5E8"
    border_strong: "#C7CDD6"
    text_main: "#1F1F1F"
    text_sub: "#444746"
    text_muted: "#6E7275"
    accent_main: "#1A73E8"
    accent_deep: "#0B57D0"
    accent_soft: "#EDF4FF"
    accent_glow: "rgba(168, 199, 250, 0.34)"
    lfu_main: "#137333"
    lfu_soft: "#E6F4EA"
    warn_main: "#B06000"
    warn_soft: "#FEF7E0"
    danger_main: "#C5221F"
    danger_soft: "#FCE8E6"
    zombie_main: "#7627BB"
    zombie_soft: "#F3E8FD"
  dark:
    bg_page: "#131314"
    bg_shell: "#1E1F20"
    surface_card: "#1E1F20"
    surface_elevated: "#282A2C"
    surface_recessed: "#131314"
    surface_blur: "rgba(30, 31, 32, 0.82)"
    border_subtle: "rgba(227, 227, 227, 0.12)"
    border_strong: "rgba(227, 227, 227, 0.22)"
    text_main: "#E3E3E3"
    text_sub: "#C4C7C5"
    text_muted: "#9AA0A6"
    accent_main: "#8AB4F8"
    accent_deep: "#A8C7FA"
    accent_soft: "rgba(138, 180, 248, 0.14)"
    accent_glow: "rgba(138, 180, 248, 0.16)"
    lfu_main: "#81C995"
    lfu_soft: "rgba(129, 201, 149, 0.14)"
    warn_main: "#FDD663"
    warn_soft: "rgba(253, 214, 99, 0.14)"
    danger_main: "#F28B82"
    danger_soft: "rgba(242, 139, 130, 0.14)"
    zombie_main: "#C58AF9"
    zombie_soft: "rgba(197, 138, 249, 0.14)"
---

# DESIGN.md — Gemini 暖白 + 柔和天蓝微光规范

## 1. Visual Theme & Atmosphere
严格遵循 `tech-orator` 的 Gemini 参考体系：浅色采用暖白画布（`#FAF9F6`）+ 柔和天蓝壳层（`#F0F4F9`）+ 顶部克制的天蓝环境光晕；深色采用 Gemini 深炭黑（`#131314`）+ `#1E1F20 / #282A2C` 层级表面。仅悬浮顶栏与分段胶囊保留局部高斯模糊（`backdrop-filter: blur(22px)`），严禁液态玻璃与光标粒子。

## 2. Color Palette & Semantic Roles
- **主色 / LRU**：Google Gemini Blue（浅 `#1A73E8` / 深 `#8AB4F8`）
- **LFU 语义色**：Material Emerald（浅 `#137333` / 深 `#81C995`）
- **分歧警示**：琥珀金（浅 `#B06000` / 深 `#FDD663`）
- **淘汰与误杀**：珊瑚红（浅 `#C5221F` / 深 `#F28B82`）
- **僵死锁槽**：紫罗兰（浅 `#7627BB` / 深 `#C58AF9`）

## 3. Typography Rules
系统无衬线字体搭配等宽数字（`tabular-nums`），大标题简洁克制，无全大写英文装饰眉标，所有说明一语中的。

## 4. Component Stylings
- **悬浮高斯模糊顶栏**：三主板块（`1. LRU` / `2. LFU` / `3. 算法对比`）+ 内嵌二级分页切换（`算法介绍` / `动画演示`；`同屏对比` / `核心对照`）。
- **紧凑集成式演示模块**：取消独立的巨型命中率横幅与底部使用提示条，将命中率、当前请求页、判定状态与一句淘汰原因直接集成在演示模块头部。
- **物理槽位与出版级 SVG 拓扑**：柔和 16px~24px 圆角、发丝线边框、负深度凹槽与平滑指针拓扑。

## 5. Layout Principles
严格按演讲顺序排列（LRU → LFU → 算法对比），算法介绍保持一屏精炼可读，演示模块始终默认从场景 1 启动，零冗余提示语。

## 6. Depth & Elevation
暖白画布 + 柔和天蓝径向微光 → `#F0F4F9` 柔和外壳 → `#FFFFFF` 纯净哑光内容卡 → `#EEF3FA` 负深度铣削凹槽 → 高斯模糊悬浮控制栏。

## 7. Do's and Don'ts
严禁占面积的独立数字大横幅、严禁冗余操作提示语、严禁 `transition: all`、严禁液态玻璃与光标粒子。

## 8. Responsive & Print Behavior
`overflow-x: clip` 零横向溢出，移动端顶栏自动折行、双引擎自动纵向排布。

## 9. Agent Prompt Guide
所有页面样式与 SVG 图形统一读取 `:root` 及 `[data-theme="dark"]` / `@media (prefers-color-scheme: dark)` 令牌。
