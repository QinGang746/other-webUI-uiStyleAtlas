# 文案公式

25 个用于有说服力的幻灯片文案的公式。

## 核心公式

### PAS (Problem-Agitate-Solution)
**用途：** 问题页、痛点
**组成：** 问题 → 激化 → 解决方案
**模板：** "[痛点]？每[时间段]，[后果]。[解决方案] 解决了这个问题。"

### AIDA (Attention-Interest-Desire-Action)
**用途：** CTA、结尾页
**组成：** 注意 → 兴趣 → 欲望 → 行动
**模板：** "[大胆陈述]。[收益细节]。[社会证明]。[CTA]。"

### FAB (Features-Advantages-Benefits)
**用途：** 功能页、产品展示
**组成：** 功能 → 优势 → 收益
**模板：** "[功能] 让你能够[优势]，因此你可以[收益]。"

### Cost of Inaction（不作为的代价）
**用途：** 激化页、紧迫感
**组成：** 现状 → 损失 → 时间衰减
**模板：** "没有[解决方案]，你每[时间周期]都在损失[金额]。"

### Before-After-Bridge
**用途：** 转变页、案例研究
**组成：** 之前 → 之后 → 桥梁
**模板：** "[之前的痛点]。[期望的之后状态]。[你的解决方案] 就是那座桥梁。"

## 公式与幻灯片的对应关系

| 幻灯片类型 | 主要公式 | 情绪 |
|------------|-----------------|---------|
| 标题/钩子 | AIDA, Hook | 好奇 |
| 问题 | PAS, Agitate | 挫败 |
| 成本/风险 | Cost of Inaction | 恐惧 |
| 解决方案 | FAB, BAB | 希望 |
| 功能 | FAB | 信心 |
| 增长势头 | Proof Stack | 信任 |
| 社会证明 | Testimonial | 信任 |
| 定价 | Value Stack | 信心 |
| CTA | AIDA, Urgency | 紧迫 |

## 标题模式

### 强效词
- "停止[坏事]"
- "在[时间范围]内获得[期望结果]"
- "[形容词]式的[行动]方式"
- "为什么[受众]选择[产品]"
- "[数字] 种[达成目标]的方法"

### 对比模式
- "[旧方式] 已死。认识 [新方式]。"
- "不要[坏行为]。相反，要[好行为]。"
- "从[痛点]到[收益]。"

### 社会证明模式
- "[数字]+ [用户/公司]信赖[产品]"
- "加入[知名公司]和[知名公司]"
- "曾见于[出版物]"

## 搜索命令

```bash
# Find formula for slide type
python ../design-system/scripts/search-slides.py "problem agitation" -d copy

# Get emotion-appropriate formula
python ../design-system/scripts/search-slides.py "urgency cta" -d copy
```

## 快速参考

| 需求 | 使用公式 |
|------|------------|
| 制造紧迫感 | Cost of Inaction, Scarcity |
| 建立信任 | Social Proof, Testimonial |
| 展示价值 | FAB, Value Stack |
| 推动行动 | AIDA, CTA |
| 讲述故事 | BAB, Story Arc |
| 呈现数据 | Proof Stack |
