# 视觉系统：科技奖蓝白红

省部级科技奖答辩的主流视觉范式：白底承载密度，深海蓝建立权威，朱红只用来标数字与结论。全篇锁定一套，不跨套混用。

## 一、配色表

| 角色 | 色值 | 用途 |
| --- | --- | --- |
| 画布底色 | `#FFFFFF` | 主背景，全篇纯白 |
| 底层冷白 | `#F7F9FC` / `#F8FBFF` | 极淡分区底、卡片内浅底 |
| **主色 深海蓝** | `#124899` | 页眉编号徽章、观点横幅、主标题、表头、收尾条 |
| 深档 深海军蓝 | `#0C3575` | 封面/封底斜切底块、目录左栏、次级表头 |
| 中蓝 | `#2B6FD6` | 流程箭头、图表第二序列、二级框线、渐变高光 |
| 浅冰蓝 | `#EDF4FC` | 卡片淡底、斑马纹、标签胶囊底 |
| **强调 朱红** | `#C82829` | 关键指标、次级观点条、底部金句、痛点标记 |
| 淡暖红底 | `#FDF2F2` | 红色标签底、红卡内衬 |
| 红细线 | `#F5C2C2` | 红卡描边、副观点条上边框 |
| 淡蓝细线 | `#CBD9EC` / `#B8D0EE` | 卡片描边、表格线 |
| 中性细线 | `#E2E8F0` / `#D8E4F2` | 页脚分隔线、内部分隔 |
| 主文本 | `#162033` / `#1E293B` | 标题、正文 |
| 次文本 | `#334155` / `#475569` | 卡片正文、说明 |
| 辅助字 | `#64748B` | 页脚来源、口径注释 |
| 反白辅助 | `#BFDBFE` / `#93C5FD` | 深底上的小字、编号前缀 |

**色彩纪律**：主色族 35–55%，白底 30–55%，浅冰蓝 0–35%，朱红 ≤5%，金色 = 0。禁玫红、禁彩虹渐变、禁纯黑大底、禁大面积暖色。

## 二、字体与字号阶梯

字体族统一：`'Microsoft YaHei', 'PingFang SC', 'Helvetica Neue', Arial, sans-serif`（≤2 套，不混宋黑）。

| 层级 | 字号 | 字重 | 用途 |
| --- | --- | --- | --- |
| 封面主标 | 44–48 | Bold | 封面双行主标题 |
| 封面副导语 | 17 | Regular | 封面定位句 |
| 致谢主标 | 48 | Bold | 收尾页 |
| 章节大字 | 44 | Bold | 目录页「汇报目录」 |
| 页眉编号 | 20 | Bold | 深蓝徽章内 `1.1` |
| 页眉标题 | 25 | Bold | 每页主标题 |
| 观点横幅 | 19 | Bold | 深蓝横幅（核心页最强） |
| 副观点条 | 15 | Bold | 淡红条 |
| 卡片小标 | 15–17 | Bold | 卡片顶条标题 |
| 正文 | 13–14.5 | Regular | 卡片要点、段落 |
| 表格 | 12–12.5 | Regular | 表头 Bold 反白 |
| KPI 数字 | 21–28 | Bold | 单卡核心数字（≥72 才需独占一行，本系统内一般不到） |
| 页脚 | 12–13 | Regular/Bold | 来源灰、页码主色 |
| 深底小字 | 11.5–12 | Regular | 反白辅助说明 |

相邻层级字号差 ≥2px；同页文字样式组合 ≤4 种。

## 三、母版骨架（内容页）

```
画布 1280 × 720
padding: 22px 42px 16px 42px      → 内容可用宽 1196，高 682

A 页眉区   height 42（含徽章/标题/胶囊/品牌）+ 2px 贯通线 marginTop 6
           ↑ 徽章与标题左对齐；胶囊/logo/名称右对齐；两者垂直居中

C 主内容区 height 590，marginTop 10，justifyContent: space-between
           ↑ 内部按内容块数量均分，块间 gap 12–18

D 页脚区   height 26，paddingTop 5，borderTop 1px #E2E8F0
           ↑ 左来源 右页码
```

**页眉代码骨架**（全篇复制同一份，只改编号与标题）：

```jsx
<Box style={{ flexDirection: 'column' }}>
  <Box style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', height: 42 }}>
    <Box style={{ flexDirection: 'row', alignItems: 'center', gap: 12 }}>
      <Box style={{ background: '#124899', borderRadius: 3, paddingTop: 4, paddingBottom: 4, paddingLeft: 12, paddingRight: 12 }}>
        <Text style={{ fontSize: 20, fontWeight: 'bold', color: '#FFFFFF' }}>3.1</Text>
      </Box>
      <Text style={{ fontSize: 25, fontWeight: 'bold', color: '#124899' }}>页面主标题</Text>
    </Box>
    <Box style={{ flexDirection: 'row', alignItems: 'center', gap: 12 }}>
      <Box style={{ background: '#EDF4FC', border: '1px solid #CBD9EC', borderRadius: 12, paddingTop: 3, paddingBottom: 3, paddingLeft: 12, paddingRight: 12 }}>
        <Text style={{ fontSize: 13, fontWeight: 'bold', color: '#124899' }}>03 核心技术</Text>
      </Box>
      <Image src="assets/logo.png" style={{ width: 26, height: 26, borderRadius: 6 }} />
      <Text style={{ fontSize: 16, fontWeight: 'bold', color: '#124899' }}>品牌名</Text>
    </Box>
  </Box>
  <Box style={{ width: '100%', height: 2, background: '#124899', marginTop: 6 }} />
</Box>
```

## 四、封面与收尾页底图（斜切几何）

封面与致谢页共用一套几何底图，建立首尾呼应。四层结构：极淡折面 → 斜切过渡 → 深蓝主体 → 底部红蓝点缀。

```jsx
<svg width={1280} height={720} viewBox="0 0 1280 720" style={{ position: 'absolute', top: 0, left: 0 }}>
  {/* 顶部极淡冷蓝折面 */}
  <polygon points="0,0 440,0 240,145 0,195" fill="#EEF5FD" />
  <polygon points="1280,0 880,0 1070,130 1280,175" fill="#F1F6FC" />
  <polygon points="0,0 160,0 0,110" fill="#DCEAF9" opacity="0.7" />
  <polygon points="1280,0 1130,0 1280,95" fill="#DCEAF9" opacity="0.65" />
  {/* 底部斜切深蓝承托区 */}
  <polygon points="0,470 520,535 1280,478 1280,720 0,720" fill="#2B6FD6" opacity="0.22" />
  <polygon points="0,492 540,545 1280,496 1280,720 0,720" fill="#124899" />
  <polygon points="0,515 620,552 1280,518 1280,720 0,720" fill="#0C3575" />
  {/* 斜边高光 */}
  <polyline points="0,492 540,545 1280,496" fill="none" stroke="#60A5FA" strokeWidth="2.5" opacity="0.75" />
  {/* 底部红蓝点缀 */}
  <rect x="0" y="712" width="960" height="8" fill="#1E5BB8" />
  <rect x="960" y="712" width="320" height="8" fill="#C82829" />
</svg>
```

深蓝多边形左边缘在 y≈492–552 区间，因此文字信息区必须放在 `y > 560` 的位置，避免压到斜边。

## 五、与其他风格的区分

| 风格 | 主色 | 识别特征 | 适用 |
| --- | --- | --- | --- |
| **科技奖蓝白红**（本系统） | `#124899` + `#C82829` | 编号徽章页眉、深蓝观点横幅、斜切底图 | 省部级科技奖、成果鉴定、验收 |
| 教学创新框架风 | 亮蓝 `#1D6FD8` | 顶部四枚胶囊章节条、辐射环/金字塔/双环框架图 | 教学比赛、课程建设 |
| 红金政务风 | 正红 + 金 | 对称庄重、纹样 | 党政汇报（本技能不用） |
| 学术答辩风 | `#1E4FA8` | 极简顶条、无横幅 | 学位论文答辩 |

用户给的参考案例若属亮蓝胶囊风，可只借用其**框架图结构**（辐射环、金字塔、闭环），配色仍走科技奖蓝白红，避免风格打架。
