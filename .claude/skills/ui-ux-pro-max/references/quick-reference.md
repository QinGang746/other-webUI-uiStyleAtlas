# Quick Reference — 完整规则集（全部 10 个类别）

在进行 UI 评审/审计时，或需要查看超出 SKILL.md 优先级表中某类别的完整检查清单时，加载本文件。每条规则也逐字收录于 `data/ux-guidelines.csv` / `data/app-interface.csv`，并可通过 `--domain ux` / `--domain web` 搜索获取——本文件是一份静态索引，便于快速浏览而无需往返搜索。

## 目录

- [1. Accessibility (CRITICAL)](#1-accessibility-critical)
- [2. Touch & Interaction (CRITICAL)](#2-touch--interaction-critical)
- [3. Performance (HIGH)](#3-performance-high)
- [4. Style Selection (HIGH)](#4-style-selection-high)
- [5. Layout & Responsive (HIGH)](#5-layout--responsive-high)
- [6. Typography & Color (MEDIUM)](#6-typography--color-medium)
- [7. Animation (MEDIUM)](#7-animation-medium)
- [8. Forms & Feedback (MEDIUM)](#8-forms--feedback-medium)
- [9. Navigation Patterns (HIGH)](#9-navigation-patterns-high)
- [10. Charts & Data (LOW)](#10-charts--data-low)

## 快速参考

<a id="1-accessibility-critical"></a>
### 1. 无障碍（CRITICAL）

- `color-contrast` - 普通文字的最低对比度为 4.5:1（大号文字 3:1）；Material Design
- `focus-states` - 交互元素上显示可见的焦点环（2–4px；Apple HIG、MD）
- `alt-text` - 为有意义的图片提供描述性替代文本
- `aria-labels` - 仅图标按钮使用 aria-label；原生端使用 accessibilityLabel（Apple HIG）
- `icon-context` - 语义取决于用途：可见文字旁的装饰性图标从无障碍树隐藏；有意义的图标需要替代文本；图标控件需要无障碍名称及适用的状态
- `keyboard-nav` - Tab 顺序与视觉顺序一致；完整的键盘支持（Apple HIG）
- `form-labels` - 使用带 for 属性的 label
- `skip-links` - 为键盘用户提供跳到主内容区的链接
- `heading-hierarchy` - 按序使用 h1→h6，不跳级
- `color-not-only` - 不要只用颜色传达信息（增加图标/文字）
- `dynamic-type` - 支持系统文字缩放；避免文字变大时被截断（Apple Dynamic Type、MD）
- `reduced-motion` - 遵循 prefers-reduced-motion；在用户要求时减少/禁用动画（Apple Reduced Motion API、MD）
- `voiceover-sr` - 有意义的 accessibilityLabel/accessibilityHint；为 VoiceOver/屏幕阅读器保持逻辑阅读顺序（Apple HIG、MD）
- `escape-routes` - 在模态框和多步流程中提供取消/返回（Apple HIG）
- `keyboard-shortcuts` - 保留系统和无障碍快捷键；为拖放提供键盘替代方式（Apple HIG）
- `focus-not-obscured` - 吸顶 UI、浮层和横幅不得遮挡键盘焦点所在的控件（WCAG 2.2 AA）
- `focus-not-obscured-enhanced` - 保持整个聚焦组件可见（WCAG 2.2 AAA）
- `focus-appearance` - 验证焦点指示器面积和 3:1 状态对比度；仅有可见焦点还不够（WCAG 2.2 AAA）
- `dragging-alternative` - 每个作者控制的拖拽动作都需要单指针和键盘替代方式（WCAG 2.2 AA）
- `web-target-size` - Web 指针目标需要 24×24 CSS px 或有记录的例外；不要用原生单位代替（WCAG 2.2 AA）
- `consistent-help` - 重复出现的帮助机制在同一组页面中保持相同的相对顺序（WCAG 2.2 A）
- `redundant-entry` - 复用同一流程中已提供的信息，除非重新输入是必需的（WCAG 2.2 A）
- `accessible-authentication` - 允许密码管理器和粘贴；提供非认知型认证路径（WCAG 2.2 Minimum、AA）。数据集中未收录 Enhanced AAA 准则
- `auto-rotation-controls` - 轮播和动态内容需要暂停/停止控件，并必须在聚焦或减少动态效果时停止（WAI）
- `contextual-live-badge-updates` - 将变化的计数/状态作为完整的上下文短语播报，且不移动焦点；使用一个合适的 live/status 区域，仅在必要时使用原子更新

<a id="2-touch--interaction-critical"></a>
### 2. 触摸与交互（CRITICAL）

- `touch-target-size` - 最小 44×44pt（Apple）/ 48×48dp（Material）；必要时将命中区域扩展到视觉边界之外
- `touch-spacing` - 触摸目标之间至少 8px/8dp 间隔（Apple HIG、MD）
- `hover-vs-tap` - 主要交互使用点击/轻触；不要仅依赖 hover
- `loading-buttons` - 异步操作期间禁用按钮；显示 spinner 或进度
- `error-feedback` - 在问题附近提供清晰的错误消息
- `cursor-pointer` - 为可点击元素添加 cursor-pointer（Web）
- `gesture-conflicts` - 避免在主内容上使用水平滑动；优先垂直滚动
- `tap-delay` - 使用 touch-action: manipulation 减少 300ms 延迟（Web）
- `standard-gestures` - 一致地使用平台标准手势；不要重新定义（例如返回滑动、捏合缩放）（Apple HIG）
- `system-gestures` - 不要阻塞系统手势（控制中心、返回滑动等）（Apple HIG）
- `press-feedback` - 按下时的视觉反馈（涟漪/高亮；MD 状态层）
- `haptic-feedback` - 确认和重要操作使用触觉反馈；避免过度使用（Apple HIG）
- `gesture-alternative` - 不要依赖纯手势交互；关键操作始终提供可见控件
- `safe-area-awareness` - 让主要触摸目标远离刘海、灵动岛、手势条和屏幕边缘
- `no-precision-required` - 避免要求精准点击小图标或细边缘
- `swipe-clarity` - 滑动操作必须显示清晰的可见提示或暗示（箭头、标签、教程）
- `drag-threshold` - 在开始拖拽前设置移动阈值，避免误拖拽

<a id="3-performance-high"></a>
### 3. 性能（HIGH）

- `image-optimization` - 使用 WebP/AVIF、响应式图片（srcset/sizes），懒加载非关键资源
- `image-dimension` - 声明 width/height 或使用 aspect-ratio 防止布局偏移（Core Web Vitals：CLS）
- `font-loading` - 使用 font-display: swap/optional 避免文字不可见（FOIT）；预留空间以减少布局偏移（MD）
- `font-preload` - 仅预加载关键字体；避免对每个变体都过度使用 preload
- `critical-css` - 优先处理首屏 CSS（内联关键 CSS 或提前加载样式表）
- `lazy-loading` - 通过动态 import / 路由级拆分懒加载非首屏组件
- `bundle-splitting` - 按路由/功能拆分代码（React Suspense / Next.js dynamic），减少初始加载和 TTI
- `third-party-scripts` - 以 async/defer 加载第三方脚本；审计并移除不必要的脚本（MD）
- `reduce-reflows` - 避免频繁的布局读写；先批量读取 DOM 再批量写入
- `content-jumping` - 为异步内容预留空间，避免布局跳动（Core Web Vitals：CLS）
- `lazy-load-below-fold` - 对首屏以下的图片和重型媒体使用 loading="lazy"
- `virtualize-lists` - 对 50+ 项的列表进行虚拟化，提升内存效率与滚动性能
- `main-thread-budget` - 保持每帧工作约在 16ms 以内以达到 60fps；将重任务移出主线程（HIG、MD）
- `progressive-loading` - 对 >1s 的操作使用骨架屏/微光效果，而非长时间阻塞的 spinner（Apple HIG）
- `input-latency` - 点击/滚动的输入延迟保持在约 100ms 以内（Material 响应性标准）
- `tap-feedback-speed` - 在点击后 100ms 内提供视觉反馈（Apple HIG）
- `debounce-throttle` - 对高频事件（scroll、resize、input）使用防抖/节流
- `offline-support` - 提供离线状态提示和基本降级（PWA / 移动端）
- `network-fallback` - 为慢速网络提供降级模式（低分辨率图片、更少动画）

<a id="4-style-selection-high"></a>
### 4. 风格选择（HIGH）

- `style-match` - 风格与产品类型匹配（使用 `--design-system` 获取推荐）
- `consistency` - 所有页面使用相同风格
- `no-emoji-icons` - 使用 SVG 图标（Heroicons、Lucide），而非 emoji
- `color-palette-from-product` - 从产品/行业选择调色板（搜索 `--domain color`）
- `effects-match-style` - 阴影、模糊、圆角与所选风格一致（玻璃 / 扁平 / 黏土等）
- `platform-adaptive` - 尊重平台惯例（iOS HIG 与 Material）：导航、控件、字体排印、动效
- `state-clarity` - 让 hover/pressed/disabled 状态视觉上清晰可辨，同时保持风格（Material 状态层）
- `elevation-consistent` - 为卡片、面板、模态框使用一致的高度/阴影刻度；避免随意的阴影值
- `dark-mode-pairing` - 同时设计浅色/深色变体，保持品牌、对比度与风格一致
- `icon-style-consistent` - 在整个产品中使用同一套图标/视觉语言（描边宽度、圆角半径）
- `system-controls` - 优先使用原生/系统控件而非完全自定义控件；仅在品牌需要时自定义（Apple HIG）
- `blur-purpose` - 用模糊表示背景可关闭（模态框、面板），而非作为装饰（Apple HIG）
- `primary-action` - 每个屏幕只应有一个主要 CTA；次要操作在视觉上从属（Apple HIG）

<a id="5-layout--responsive-high"></a>
### 5. 布局与响应式（HIGH）

- `viewport-meta` - width=device-width initial-scale=1（绝不禁止缩放）
- `mobile-first` - 移动优先设计，再向上扩展到平板和桌面
- `breakpoint-consistency` - 使用系统化断点（例如 375 / 768 / 1024 / 1440）
- `readable-font-size` - 移动端正文至少 16px（避免 iOS 自动缩放）
- `line-length-control` - 移动端每行 35–60 字符；桌面端 60–75 字符
- `horizontal-scroll` - 移动端无水平滚动；确保内容适配视口宽度
- `spacing-scale` - 使用 4pt/8dp 递增间距系统（Material Design）
- `touch-density` - 组件间距对触摸保持舒适：不局促，也不会导致误触
- `container-width` - 桌面端一致的最大宽度（max-w-6xl / 7xl）
- `z-index-management` - 定义分层的 z-index 刻度（例如 0 / 10 / 20 / 40 / 100 / 1000）
- `fixed-element-offset` - 固定导航栏/底栏必须为下层内容预留安全内边距
- `scroll-behavior` - 避免干扰主滚动体验的嵌套滚动区域
- `viewport-units` - 移动端优先使用 min-h-dvh 而非 100vh
- `orientation-support` - 保持布局在横屏模式下可读且可操作
- `content-priority` - 移动端先展示核心内容；折叠或隐藏次要内容
- `visual-hierarchy` - 通过尺寸、间距、对比度建立层级——而非仅靠颜色
- `compact-label-overflow` - 根据语义选择徽章、状态标签、筛选 chip 或可移除值；保持关键标签可用，并向指针和键盘用户披露无法避免的截断
- `chip-collection-reflow` - 在缩小标签前先让集合换行；将 `+n` 溢出摘要做成可操作的展开控件，而不是隐藏数值

<a id="6-typography--color-medium"></a>
### 6. 字体排印与颜色（MEDIUM）

- `line-height` - 正文使用 1.5-1.75
- `line-length` - 每行限制在 65-75 个字符
- `font-pairing` - 匹配标题/正文字体的气质
- `font-scale` - 一致的字号刻度（例如 12 14 16 18 24 32）
- `contrast-readability` - 浅色背景上用深色文字（例如白色上的 slate-900）
- `text-styles-system` - 使用平台字体系统：iOS 11 Dynamic Type 样式 / Material 5 字体角色（display、headline、title、body、label）（HIG、MD）
- `weight-hierarchy` - 使用字重强化层级：标题加粗（600–700）、正文常规（400）、标签中等（500）（MD）
- `color-semantic` - 定义语义颜色 token（primary、secondary、error、surface、on-surface），而非在组件中使用原始十六进制色值（Material 颜色系统）
- `color-dark-mode` - 深色模式使用降饱和度/更亮的色调变体，而非简单反色；单独测试对比度（HIG、MD）
- `color-accessible-pairs` - 前景/背景配色必须达到 4.5:1（AA）或 7:1（AAA）；使用工具验证（WCAG、MD）
- `color-not-decorative-only` - 功能性颜色（错误红、成功绿）必须包含图标/文字；避免仅靠颜色表意（HIG、MD）
- `truncation-strategy` - 优先换行而非截断；截断时使用省略号，并通过 tooltip/展开提供完整文本（Apple HIG）
- `letter-spacing` - 尊重各平台的默认字距；避免正文使用过紧的字距（HIG、MD）
- `number-tabular` - 数据列、价格和计时器使用等宽数字，防止布局偏移
- `whitespace-balance` - 有意识地使用留白对相关项分组、区块之间分隔；避免视觉杂乱（Apple HIG）
- `heading-line-balance` - 对短标题使用平衡换行作为渐进增强、由用户代理控制的启发式；保持自然换行可读，绝不用一刀切的不换行空格强行绑定末尾单词
- `long-token-wrapping` - 让 URL、ID 和用户内容通过 `overflow-wrap: anywhere` 与可收缩的 flex/grid 文本子项重新换行；不要对普通正文使用 `word-break: break-all`

<a id="7-animation-medium"></a>
### 7. 动画（MEDIUM）

- `duration-timing` - 根据距离、复杂度、平台和用户场景选择共享动效 token；测试反馈是否保持响应，而不是把一个时长范围当作普适标准
- `transform-performance` - 仅使用 transform/opacity；避免动画化 width/height/top/left
- `loading-states` - 让反馈匹配预期等待时间以及平台/组件指导；既避免近即时操作的闪烁指示器，也避免没有解释的漫长等待
- `excessive-motion` - 每个视图最多动画化 1-2 个关键元素
- `easing` - 进入时用减速、离开时用加速，真正恒速的进度或旋转则用线性运动
- `motion-meaning` - 每个动画都必须表达因果关系，而非仅为装饰（Apple HIG）
- `state-transition` - 状态变化（hover / active / expanded / collapsed / modal）应平滑动画，而非突变
- `continuity` - 页面/屏幕切换应保持空间连续性（共享元素、方向性滑动）（Apple HIG）
- `parallax-subtle` - 克制使用视差；必须尊重 reduce-motion，不引起方向迷失（Apple HIG）
- `spring-physics` - 优先使用基于弹簧/物理的曲线而非线性或 cubic-bezier，以获得自然手感（Apple HIG 流畅动画）
- `exit-faster-than-enter` - 退出动画比进入动画短（约为进入时长的 ~60–70%）以显得响应迅速（MD motion）
- `stagger-sequence` - 列表/网格项入场时每项间隔 30–50ms 错开；避免全部同时出现或过慢展开（MD）
- `shared-element-transition` - 使用共享元素/主视觉过渡实现屏幕间的视觉连续性（MD、HIG）
- `interruptible` - 动画必须可中断；用户点击/手势立即取消进行中的动画（Apple HIG）
- `no-blocking-animation` - 动画期间绝不阻塞用户输入；UI 必须保持可交互（Apple HIG）
- `fade-crossfade` - 同一容器内的内容替换使用交叉淡入淡出（MD）
- `scale-feedback` - 可点击的卡片/按钮按下时使用细微缩放（0.95–1.05）；松开时恢复（HIG、MD）
- `gesture-feedback` - 拖拽、滑动和捏合必须提供跟随手指的实时视觉响应（MD Motion）
- `hierarchy-motion` - 用平移/缩放方向表达层级：从下方进入 = 更深，向上退出 = 返回（MD）
- `motion-consistency` - 全局统一时长/缓动 token；所有动画共享相同的节奏与手感
- `opacity-threshold` - 淡出的元素不应停留在低于 0.2 的不透明度；要么完全淡出，要么保持可见
- `modal-motion` - 模态框/面板应从其触发源动画出现（缩放+淡入或滑入）以提供空间语境（HIG、MD）
- `navigation-direction` - 前进导航向左/向上动画；后退导航向右/向下动画——保持方向逻辑一致（HIG）
- `layout-shift-avoid` - 动画不得引起布局重排或 CLS；位置变化使用 transform
- `cancellable-state-transitions` - 快速状态变化必须安全地取消/替换先前的微交互，明确设置新的最终状态，且绝不依赖动画结束事件来保证正确性

<a id="8-forms--feedback-medium"></a>
### 8. 表单与反馈（MEDIUM）

- `input-labels` - 每个输入框都有可见标签（不能仅有 placeholder）
- `error-placement` - 在相关字段下方显示具体错误，并用 aria-describedby 关联
- `submit-feedback` - 提交时先加载，再显示成功/错误状态
- `ime-composition-enter` - 对于自定义 Web Enter 快捷键，先取消已处理的 Enter 默认行为，再做 isComposing/229 防护；将输入法确认与提交分开，保留换行/修饰键策略，并提供显式提交按钮
- `required-indicators` - 标明必填字段（例如星号）
- `empty-states` - 无内容时提供有帮助的提示与操作
- `toast-dismiss` - Toast 在 3-5s 后自动消失
- `confirmation-dialogs` - 破坏性操作前先确认
- `input-helper-text` - 在复杂输入框下方提供常驻辅助文字，而非仅依赖 placeholder（Material Design）
- `disabled-states` - 禁用元素使用降低的不透明度（0.38–0.5）+ 光标变化 + 语义属性（MD）
- `progressive-disclosure` - 渐进式展示复杂选项；不要一开始就淹没用户（Apple HIG）
- `inline-validation` - 在失焦时校验（而非每次按键）；仅在用户完成输入后显示错误（MD）
- `input-type-keyboard` - 使用语义输入类型（email、tel、number）以触发正确的移动端键盘（HIG、MD）
- `password-toggle` - 为密码字段提供显示/隐藏切换（MD）
- `autofill-support` - 使用 autocomplete / textContentType 属性以便系统自动填充（HIG、MD）
- `undo-support` - 为破坏性或批量操作提供撤销（例如“撤销删除”toast）（Apple HIG）
- `success-feedback` - 用简短的视觉反馈确认已完成的操作（对勾、toast、颜色闪烁）（MD）
- `error-recovery` - 错误消息必须包含清晰的恢复路径（重试、编辑、帮助链接）（HIG、MD）
- `multi-step-progress` - 多步流程显示步骤指示器或进度条；允许返回导航（MD）
- `form-autosave` - 长表单应自动保存草稿，防止误关闭造成数据丢失（Apple HIG）
- `sheet-dismiss-confirm` - 关闭有未保存更改的面板/模态框前先确认（Apple HIG）
- `error-clarity` - 错误消息必须说明原因 + 如何修复（不只是“Invalid input”）（HIG、MD）
- `field-grouping` - 按逻辑对相关字段分组（fieldset/legend 或视觉分组）（MD）
- `read-only-distinction` - 只读状态在视觉和语义上都应与禁用状态不同（MD）
- `focus-management` - 提交失败且存在多个错误后，聚焦错误摘要；若无摘要，则聚焦第一个无效字段
- `error-summary` - 提交失败后在顶部放置可聚焦摘要，将每一项链接到对应无效字段，并保留行内字段错误
- `touch-friendly-input` - 移动端输入框高度 ≥44px 以满足触摸目标要求（Apple HIG）
- `destructive-emphasis` - 破坏性操作使用语义危险色（红色），并在视觉上与主要操作分开（HIG、MD）
- `toast-accessibility` - Toast 不得抢占焦点；使用 aria-live="polite" 供屏幕阅读器播报（WCAG）
- `aria-live-errors` - 表单错误使用 aria-live 区域或 role="alert" 通知屏幕阅读器（WCAG）
- `contrast-feedback` - 错误和成功状态颜色必须达到 4.5:1 对比度（WCAG、MD）
- `timeout-feedback` - 请求超时必须显示清晰反馈并提供重试选项（MD）
- `error-clears-on-fix` - 一旦值有效，立即移除字段的错误消息、错误样式和 aria-invalid；字段一旦显示错误，就在输入时重新校验，并在重新提交时丢弃过期的摘要项（Baymard、WCAG 3 草案）
- `no-premature-validation` - 在用户输入内容并离开字段之前不要标记该字段；在提交时报告空的必填字段（Baymard、NN/g、GOV.UK）
- `keep-input-on-error` - 提交失败后再次显示表单，保留所有已输入的值，无论通过与否；绝不重置或清空（GOV.UK、NN/g）
- `submit-not-pre-disabled` - 保持提交按钮可用，点击时说明需修正之处；仅在请求进行中时禁用它，并使用幂等键（Vercel、GOV.UK）
- `unsaved-changes-guard` - 存在未保存修改时，在离开、关闭或取消前先询问；没有任何变化时绝不询问（Vercel）
- `forgiving-formats` - 裁剪空白，忽略数字和编码中的空格、连字符和括号，并接受姓名中的重音符号和撇号（GOV.UK、Vercel）
- `allow-paste` - 绝不阻止粘贴，包括密码、确认密码和一次性验证码字段（Vercel）
- `persistent-errors` - 错误保持显示直到被修复或关闭；自动消失的 toast 仅用于非关键确认（WCAG）
- `dialog-focus` - 打开时把焦点移入模态框，Tab 保持在内部，按 Escape 关闭并在关闭时把焦点返回打开者（WAI-ARIA APG）

<a id="9-navigation-patterns-high"></a>
### 9. 导航模式（HIGH）

- `bottom-nav-limit` - 底部导航最多 5 项；图标配文字标签（Material Design）
- `drawer-usage` - 抽屉/侧边栏用于次级导航，而非主要操作（Material Design）
- `back-behavior` - 返回导航必须可预期且一致；保留滚动位置/状态（Apple HIG、MD）
- `deep-linking` - 所有关键屏幕都必须可通过深链/URL 到达，以便分享和通知（Apple HIG、MD）
- `tab-bar-ios` - iOS：使用底部 Tab Bar 做顶层导航（Apple HIG）
- `top-app-bar-android` - Android：使用带导航图标的 Top App Bar 作为主要结构（Material Design）
- `nav-label-icon` - 导航项必须同时有图标和文字标签；仅图标的导航损害可发现性（MD）
- `nav-state-active` - 当前所在位置必须在导航中视觉高亮（颜色、字重、指示器）（HIG、MD）
- `nav-hierarchy` - 主导航（标签/底栏）与次级导航（抽屉/设置）必须清晰区分（MD）
- `modal-escape` - 模态框和面板必须提供清晰的关闭/退出可见操作；移动端支持下滑关闭（Apple HIG）
- `search-accessible` - 搜索必须易于到达（顶栏或标签）；提供最近/推荐查询（MD）
- `breadcrumb-web` - Web：对 3+ 级深层级使用面包屑帮助定位（MD）
- `state-preservation` - 返回时必须恢复之前的滚动位置、筛选状态和输入内容（HIG、MD）
- `gesture-nav-support` - 支持系统手势导航（iOS 返回滑动、Android 预测性返回）且不冲突（HIG、MD）
- `tab-badge` - 谨慎使用导航项上的徽章表示未读/待处理；用户访问后清除（HIG、MD）
- `overflow-menu` - 当操作超出可用空间时，使用溢出/更多菜单而非硬塞（MD）
- `bottom-nav-top-level` - 底部导航仅用于顶层屏幕；绝不在其中嵌套子导航（MD）
- `adaptive-navigation` - 大屏（≥1024px）优先侧边栏；小屏使用底部/顶部导航（Material Adaptive）
- `back-stack-integrity` - 绝不静默重置导航栈或意外跳回首页（HIG、MD）
- `navigation-consistency` - 导航位置必须在所有页面中保持一致；不要按页面类型改变
- `avoid-mixed-patterns` - 不要在同一层级混用 Tab + Sidebar + Bottom Nav
- `modal-vs-navigation` - 不得将模态框用于主要导航流程；它们会打断用户路径（HIG）
- `focus-on-route-change` - 页面切换后，将焦点移到主内容区域以供屏幕阅读器用户使用（WCAG）
- `persistent-nav` - 核心导航必须从深层页面仍可到达；不要将其完全隐藏在子流程中（HIG、MD）
- `destructive-nav-separation` - 危险操作（删除账户、退出登录）必须在视觉和空间上与普通导航项分开（HIG、MD）
- `empty-nav-state` - 当导航目标不可用时，说明原因而非静默隐藏（MD）

<a id="10-charts--data-low"></a>
### 10. 图表与数据（LOW）

- `chart-type` - 图表类型与数据类型匹配（趋势 → 折线，对比 → 柱状，占比 → 饼图/环形图）
- `color-guidance` - 使用无障碍调色板；避免仅靠红/绿配色对色盲用户造成障碍（WCAG、MD）
- `data-table` - 提供表格替代方案以保障无障碍；仅图表对屏幕阅读器不友好（WCAG）
- `pattern-texture` - 用图案、纹理或形状补充颜色，使数据不依赖颜色也能区分（WCAG、MD）
- `legend-visible` - 始终显示图例；放在图表附近，不要脱离到滚动折叠以下（MD）
- `tooltip-on-interact` - 在 hover（Web）或轻触（移动端）时提供 tooltip/数据标签显示精确值（HIG、MD）
- `axis-labels` - 坐标轴标注单位与可读刻度；移动端避免截断或旋转标签
- `responsive-chart` - 图表在小屏上必须重排或简化（例如水平柱状代替垂直、减少刻度）
- `empty-data-state` - 无数据时显示有意义的空状态（“暂无数据”+ 引导），而非空白图表（MD）
- `loading-chart` - 图表数据加载时使用骨架屏或微光占位；不要显示空的坐标轴框架
- `animation-optional` - 图表入场动画必须尊重 prefers-reduced-motion；数据应立即可读（HIG）
- `large-dataset` - 对 1000+ 数据点进行聚合或采样；提供下钻查看详情，而非全部渲染（MD）
- `number-formatting` - 坐标轴和标签中的数字、日期、货币使用区域感知格式（HIG、MD）
- `touch-target-chart` - 可交互图表元素（点、扇区）必须有 ≥44pt 点击区域或在触摸时扩大（Apple HIG）
- `no-pie-overuse` - 类别超过 5 个时避免饼图/环形图；改用柱状图以求清晰
- `contrast-data` - 数据线/柱与背景对比度 ≥3:1；数据文字标签 ≥4.5:1（WCAG）
- `legend-interactive` - 图例应可点击以切换系列可见性（MD）
- `direct-labeling` - 对小数据集，直接在图表上标注数值以减少视线移动
- `tooltip-keyboard` - Tooltip 内容必须可通过键盘到达，不能仅依赖 hover（WCAG）
- `sortable-table` - 数据表格必须支持排序，并用 aria-sort 指示当前排序状态（WCAG）
- `axis-readability` - 坐标轴刻度不能拥挤；保持可读间距，小屏自动跳过
- `data-density` - 限制每张图表的信息密度，避免认知过载；必要时拆分为多张图表
- `trend-emphasis` - 强调数据趋势而非装饰；避免遮挡数据的重渐变/阴影
- `gridline-subtle` - 网格线应低对比度（例如 gray-200），以免与数据竞争
- `focusable-elements` - 可交互图表元素（点、柱、扇区）必须可键盘导航（WCAG）
- `screen-reader-summary` - 提供描述图表关键洞察的文本摘要或 aria-label 供屏幕阅读器使用（WCAG）
- `error-state-chart` - 数据加载失败必须显示错误消息及重试操作，而非破损/空白图表
- `export-option` - 对数据密集型产品，提供图表数据的 CSV/图片导出
- `drill-down-consistency` - 下钻交互必须保持清晰的返回路径和层级面包屑
- `time-scale-clarity` - 时间序列图表必须清楚标注时间粒度（日/周/月）并允许切换
- `map-attribution` - 保持 Web 地图的瓦片和数据归属信息（以及使用 Mapbox 瓦片时的 Mapbox logo）在加载时可见；绝不用 CSS 隐藏它（OSMF、Mapbox）
- `map-text-alternative` - 标注地图区域名称，并添加文本摘要以及跟随筛选条件的要素列表或表格（WCAG）
- `map-keyboard-no-drag` - 方向键平移、+/- 缩放、标记可聚焦、提供缩放按钮和搜索或坐标输入，使无需拖拽（WCAG）
- `map-not-color-alone` - 地图状态和类别除色相外还需要图标、形状、图案或标签；使用对色盲安全的配色（WCAG）
- `normalized-choropleth` - 分级统计填充显示比率或密度，绝不显示原始计数；用比例符号显示总量
- `map-color-ramps` - 使用顺序型或感知均匀的色带，不要彩虹色；亮度跟随底图；底图柔和、数据最强
- `map-popup-text` - 将弹窗中的要素属性渲染为文本（setDOMContent/setText），而非插值 HTML（XSS）
- `map-clustering` - 低缩放级别下对密集点聚类并显示计数；大型地理数据以矢量瓦片提供，而非巨大的 GeoJSON
- `map-reduced-motion` - 保持镜头飞行动画为非必需，并在 prefers-reduced-motion 下跳过自定义地图动画循环
