---
design_system: "Gallery Slate & Luminous Horizon (Sculpted Matte + Localized Gaussian Blur)"
target: "数据库缓冲池页面置换：LRU / LFU / 算法对比 三板块交互展台"
tokens:
  light:
    bg_page: "#efece6"
    surface_card: "#ffffff"
    surface_band: "#f7f5f0"
    surface_recessed: "#e5e1d8"
    surface_blur: "rgba(255, 255, 255, 0.80)"
    border_subtle: "#ded9ce"
    border_strong: "#c7c0b3"
    text_main: "#12161f"
    text_sub: "#475061"
    text_muted: "#6d7687"
    lru_accent: "#1d4ed8"
    lfu_accent: "#047857"
    diverge_accent: "#d97706"
    evict_accent: "#e11d48"
    zombie_accent: "#7c3aed"
  dark:
    bg_page: "#080b12"
    surface_card: "#111622"
    surface_band: "#0d121c"
    surface_recessed: "#06090f"
    surface_blur: "rgba(17, 22, 34, 0.82)"
    border_subtle: "rgba(226, 232, 240, 0.10)"
    border_strong: "rgba(226, 232, 240, 0.18)"
    text_main: "#f1f5f9"
    text_sub: "#b4bfd0"
    text_muted: "#7e8ca3"
    lru_accent: "#60a5fa"
    lfu_accent: "#34d399"
    diverge_accent: "#fbbf24"
    evict_accent: "#fb7185"
    zombie_accent: "#a78bfa"
---

# DESIGN.md — 画廊质感分层微光体系（三板块极简展台）

## 1. Visual Theme & Atmosphere
放弃普通后台侧栏卡片堆叠，采用**居中全宽展台 + 顶部悬浮高斯模糊三板块导航**。浅色模式为温润石灰岩画廊纸感（`#efece6`）配纯白陶瓷主展台，深色模式为黑曜石影棚（`#080b12`）配阳极碳灰展台；顶部克制地融入钴蓝/翡翠微光地平线与极细发丝顶边。严禁液态玻璃与光标粒子特效。

## 2. Color Palette & Semantic Roles
- **LRU（时间次序）**：钴蓝（`#1d4ed8` / `#60a5fa`）
- **LFU（累计频次）**：翡翠绿（`#047857` / `#34d399`）
- **策略分歧**：琥珀金（`#d97706` / `#fbbf24`）
- **淘汰与误杀**：玫红（`#e11d48` / `#fb7185`）
- **僵尸锁槽**：紫罗兰（`#7c3aed` / `#a78bfa`）

## 3. Typography Rules
主标题与比分数字采用大跨度字阶反差（比分 `46px` 等宽 `tabular-nums`，槽位页号 `22px`），去掉冗余英文大写眉标，全站仅保留精炼中文核心语义。

## 4. Component Stylings
- **三板块悬浮顶栏**：`1. LRU` / `2. LFU` / `3. 算法对比`，局部高斯模糊 `backdrop-filter: blur(22px)`。
- **原理速览 `<dialog>` 弹窗**：点击 LRU 或 LFU 板块时弹出三行精炼速览（规则、优势、短板），支持 `closedby="any"` 点击遮罩或 `Esc` 即关。
- **硬件芯片风物理槽位**：突出缓冲页号、底边能量条、单一主指标与盲区副标、待淘汰虚线红框与僵死锁槽紫框。
- **出版级 SVG 指针拓扑与面积折线图**：实时绘制双向链表置顶弧线、`min_freq` 桶指针与双引擎命中率分叉面积曲线。

## 5. Layout Principles
严格按演示顺序组织三大板块，每个板块仅配 2 个连贯场景且默认选中第 1 个场景：
1. **LRU**：常规局部性（默认） → 全表扫描冲击
2. **LFU**：常规局部性 · 同频仲裁（默认） → 历史频次僵死
3. **算法对比**：对决一 · 全表扫描冲击（默认，LFU 胜） → 对决二 · 历史频次僵死（LRU 胜）

## 6. Depth & Elevation
背景环境微光（`z-index: 0`）→ 哑光抬升主展台（`--shadow-stage`）→ 负深度铣削凹槽（`--recess-inner-shadow`）→ 悬浮高斯模糊导航与顶层 `<dialog>`。

## 7. Do's and Don'ts
仅聚焦缓冲内容、最近访问次序、频次、命中与淘汰原因及对比结果；严禁 `transition: all`、长篇说明墙、液态玻璃与光标粒子。

## 8. Responsive & Print Behavior
`overflow-x: clip` 杜绝横向滚动；移动端导航紧凑折行，双引擎对比自动上下排布。

## 9. Agent Prompt Guide
全部颜色与 SVG 绘制统一通过 `:root` / `[data-theme="dark"]` / `@media (prefers-color-scheme: dark)` 变量驱动。
