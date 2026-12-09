# 可复用版式片段

直接复制后改文字即可。所有片段已通过 slidep 布局校验，符合 1280×720 / padding 22-42-16-42 的母版约定。

## 1. 内容页外壳（页眉 + 内容 + 页脚）

```jsx
const F = "'Microsoft YaHei', 'PingFang SC', 'Helvetica Neue', Arial, sans-serif";

<Slide style={{ width: 1280, height: 720, background: '#FFFFFF', paddingTop: 22, paddingBottom: 16, paddingLeft: 42, paddingRight: 42, flexDirection: 'column', justifyContent: 'space-between', fontFamily: F }}>
  {/* A 页眉 */}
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

  {/* C 内容区：590 高，块间 space-between */}
  <Box style={{ flexDirection: 'column', justifyContent: 'space-between', height: 590, marginTop: 10 }}>
    {/* ... 内容块 ... */}
  </Box>

  {/* D 页脚 */}
  <Box style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', borderTop: '1px solid #E2E8F0', paddingTop: 5, height: 26 }}>
    <Text style={{ fontSize: 12, color: '#64748B' }}>数据来源：仓库路径 / 文档名</Text>
    <Text style={{ fontSize: 13, fontWeight: 'bold', color: '#124899' }}>07 / 12</Text>
  </Box>
</Slide>
```

## 2. 深蓝观点横幅 + 淡红副观点条（核心技术页标志）

内容区第一个块，高度约 74（10+10+19*1.35 ≈ 46，副条 7+7+15*1.35 ≈ 35）。

```jsx
<Box style={{ flexDirection: 'column', borderRadius: 5, overflow: 'hidden', border: '1px solid #124899' }}>
  <Box style={{ background: '#124899', paddingTop: 10, paddingBottom: 10, paddingLeft: 20, paddingRight: 20, alignItems: 'center' }}>
    <Text style={{ fontSize: 19, fontWeight: 'bold', color: '#FFFFFF', textAlign: 'center' }}>
      横幅正文：算法核心 + 量化结果（一句话，不加标点堆砌）
    </Text>
  </Box>
  <Box style={{ background: '#FDF2F2', paddingTop: 7, paddingBottom: 7, paddingLeft: 20, paddingRight: 20, alignItems: 'center', borderTop: '1px solid #F5C2C2' }}>
    <Text style={{ fontSize: 15, fontWeight: 'bold', color: '#C82829', textAlign: 'center' }}>
      副条正文：把不确定性 / 边界 / 合规说清楚
    </Text>
  </Box>
</Box>
```

## 3. 双线夹持总论断（章节开篇 / 目录收口）

```jsx
<Box style={{ flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: 18, height: 28 }}>
  <Box style={{ flex: 1, height: 1, background: '#94B4DF' }} />
  <Text style={{ fontSize: 18, fontWeight: 'bold', color: '#124899' }}>
    算法真实是前提，系统稳健是关键，开源可复核是最终检验
  </Text>
  <Box style={{ flex: 1, height: 1, background: '#94B4DF' }} />
</Box>
```

## 4. 深蓝竖标签卡（瓶颈源 / 编号模块）

左侧 42px 竖排文字标签 + 右侧内容。三张卡纵向堆叠，每张高 138。

```jsx
<Box style={{ flexDirection: 'row', height: 138, border: '1px solid #CBD9EC', borderRadius: 6, overflow: 'hidden', background: '#FFFFFF' }}>
  <Box style={{ width: 42, height: 138, background: '#124899', justifyContent: 'center', alignItems: 'center' }}>
    <Text style={{ fontSize: 15, fontWeight: 'bold', color: '#FFFFFF', textAlign: 'center', lineHeight: 1.35 }}>
      空<br />间<br />阻<br />隔
    </Text>
  </Box>
  <Box style={{ flex: 1, paddingTop: 12, paddingBottom: 12, paddingLeft: 14, paddingRight: 14, flexDirection: 'column', justifyContent: 'space-between', background: '#F8FBFF' }}>
    <Box style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' }}>
      <Text style={{ fontSize: 16, fontWeight: 'bold', color: '#124899' }}>卡标题</Text>
      <Box style={{ background: '#FDF2F2', border: '1px solid #F5C2C2', borderRadius: 4, paddingTop: 2, paddingBottom: 2, paddingLeft: 7, paddingRight: 7 }}>
        <Text style={{ fontSize: 12, fontWeight: 'bold', color: '#C82829' }}>量化指标</Text>
      </Box>
    </Box>
    <Text style={{ fontSize: 13, color: '#334155', lineHeight: 1.5 }}>正文说明，控制在 45 字内。</Text>
  </Box>
</Box>
```

## 5. 三列红框递进卡（攻关层次）

三张卡横排，卡间放红箭头。每卡：红标顶条 + 核心追问 + 3–4 条抓手 + 底部双蓝标签。

```jsx
<Box style={{ flex: 1, height: 446, flexDirection: 'row', alignItems: 'center', gap: 8 }}>
  {layers.map((ly, idx) => (
    <Box key={idx} style={{ flex: 1, height: 446, flexDirection: 'row', alignItems: 'center', gap: 8 }}>
      <Box style={{ flex: 1, height: 446, border: '1.5px solid #D97777', borderRadius: 6, background: '#FFFFFF', flexDirection: 'column', justifyContent: 'space-between', overflow: 'hidden' }}>
        <Box style={{ flexDirection: 'column' }}>
          <Box style={{ background: '#FDF2F2', borderBottom: '1px solid #F5C2C2', paddingTop: 10, paddingBottom: 10, alignItems: 'center' }}>
            <Text style={{ fontSize: 17, fontWeight: 'bold', color: '#C82829' }}>{ly.name}</Text>
          </Box>
          <Box style={{ background: '#F8FBFF', borderBottom: '1px solid #E2E8F0', paddingTop: 10, paddingBottom: 10, paddingLeft: 12, paddingRight: 12, minHeight: 74, justifyContent: 'center' }}>
            <Text style={{ fontSize: 13, fontWeight: 'bold', color: '#124899', lineHeight: 1.45 }}>{ly.question}</Text>
          </Box>
          <Box style={{ paddingTop: 12, paddingBottom: 8, paddingLeft: 12, paddingRight: 12, flexDirection: 'column', gap: 9 }}>
            {ly.items.map((it, ii) => (
              <Box key={ii} style={{ flexDirection: 'row', alignItems: 'flex-start', gap: 6 }}>
                <Text style={{ fontSize: 13, fontWeight: 'bold', color: '#124899', lineHeight: 1.45 }}>▸</Text>
                <Text style={{ fontSize: 13, color: '#1E293B', lineHeight: 1.45, flex: 1 }}>{it}</Text>
              </Box>
            ))}
          </Box>
        </Box>
        <Box style={{ paddingTop: 8, paddingBottom: 12, paddingLeft: 10, paddingRight: 10, flexDirection: 'column', gap: 6 }}>
          {ly.tags.map((tg, ti) => (
            <Box key={ti} style={{ background: ti === 0 ? '#124899' : '#2B6FD6', borderRadius: 4, paddingTop: 5, paddingBottom: 5, alignItems: 'center' }}>
              <Text style={{ fontSize: 13, fontWeight: 'bold', color: '#FFFFFF' }}>{tg}</Text>
            </Box>
          ))}
        </Box>
      </Box>
      {idx < 2 && <FAIcon name="arrow-right" style={{ fill: '#C82829', width: 16, height: 16 }} />}
    </Box>
  ))}
</Box>
```

## 6. 对比表（三路径 / 四态 / 能力边界）

**行高纪律**：`总高 / 行数 ≥ 40`；单元格文字 ≤6 汉字，字号 ≤12.5，否则触发 text-clipped 警告。

```jsx
<Table
  style={{ width: '100%', height: 242 }}
  defaultTextStyle={{ fontSize: 12.5, textAlign: 'left', color: '#1E293B' }}
  defaultCellStyle={{
    border: {
      left: { width: 1, color: '#CBD9EC' }, right: { width: 1, color: '#CBD9EC' },
      top: { width: 1, color: '#CBD9EC' }, bottom: { width: 1, color: '#CBD9EC' },
    },
  }}
  cells={[
    [
      { text: '评估路径', textStyle: { bold: true, color: '#FFFFFF', textAlign: 'center' }, cellStyle: { background: { color: '#124899' } } },
      { text: '典型场景', textStyle: { bold: true, color: '#FFFFFF', textAlign: 'center' }, cellStyle: { background: { color: '#124899' } } },
      { text: '核心缺陷', textStyle: { bold: true, color: '#FFFFFF', textAlign: 'center' }, cellStyle: { background: { color: '#124899' } } },
    ],
    [
      { text: '直线半径画圆', textStyle: { bold: true, textAlign: 'center' }, cellStyle: { background: { color: '#FFFFFF' } } },
      { text: '房产平台 / 示意', textStyle: { textAlign: 'center' }, cellStyle: { background: { color: '#FFFFFF' } } },
      { text: '忽视阻隔，面积高估超 1 倍', cellStyle: { background: { color: '#FFFFFF' } } },
    ],
    [
      { text: '本项目做法', textStyle: { bold: true, color: '#C82829', textAlign: 'center' }, cellStyle: { background: { color: '#FDF2F2' } } },
      { text: '开源可复跑引擎', textStyle: { bold: true, color: '#124899', textAlign: 'center' }, cellStyle: { background: { color: '#FDF2F2' } } },
      { text: '成本降 1/7，口径全透明', textStyle: { bold: true }, cellStyle: { background: { color: '#FDF2F2' } } },
    ],
  ]}
/>
```

## 7. 三列「从 A 到 B」真机卡（产品矩阵）

每列：深蓝顶条（Y 用红色高亮）+ 截图 + 要点。图片用 `contain` + 精确宽高。

```jsx
<Box style={{ flex: 1, height: 244, border: '1px solid #CBD9EC', borderRadius: 6, background: '#FFFFFF', overflow: 'hidden', flexDirection: 'column', justifyContent: 'space-between' }}>
  <Box style={{ background: '#124899', paddingTop: 7, paddingBottom: 7, paddingLeft: 12, paddingRight: 12, alignItems: 'center' }}>
    <Text style={{ fontSize: 14.5, fontWeight: 'bold', color: '#FFFFFF' }}>
      从「零散脚本」到<span style={{ color: '#FCA5A5' }}>「Web 工作台」</span>
    </Text>
  </Box>
  <Box style={{ flexDirection: 'row', gap: 12, paddingTop: 10, paddingBottom: 10, paddingLeft: 12, paddingRight: 12, alignItems: 'center', flex: 1 }}>
    <Box style={{ border: '1px solid #E2E8F0', borderRadius: 6, overflow: 'hidden', background: '#F8FBFF' }}>
      <Image src="assets/shot.jpg" style={{ width: 84, height: 180, objectFit: 'contain' }} />
    </Box>
    <Box style={{ flex: 1, flexDirection: 'column', gap: 7 }}>
      <Text style={{ fontSize: 13.5, fontWeight: 'bold', color: '#124899' }}>端名称 · 体积</Text>
      <Text style={{ fontSize: 12.5, color: '#334155', lineHeight: 1.48 }}>
        • 要点一<br />• 要点二<br />• 要点三
      </Text>
    </Box>
  </Box>
</Box>
```

## 8. 四联 KPI 带

```jsx
<Box style={{ flexDirection: 'row', gap: 14, height: 88 }}>
  {kpis.map((k, idx) => (
    <Box key={idx} style={{
      flex: 1, height: 88,
      background: k.red ? '#FDF2F2' : '#F8FBFF',
      border: k.red ? '1px solid #F5C2C2' : '1px solid #CBD9EC',
      borderRadius: 6, paddingTop: 8, paddingBottom: 8, paddingLeft: 12, paddingRight: 12,
      flexDirection: 'column', justifyContent: 'space-between', alignItems: 'center',
    }}>
      <Text style={{ fontSize: 22, fontWeight: 'bold', color: k.red ? '#C82829' : '#124899', textAlign: 'center' }}>{k.val}</Text>
      <Text style={{ fontSize: 13.5, fontWeight: 'bold', color: '#162033', textAlign: 'center' }}>{k.label}</Text>
      <Text style={{ fontSize: 11.5, color: '#64748B', textAlign: 'center' }}>{k.sub}</Text>
    </Box>
  ))}
</Box>
```

## 9. 底部收口条（三色变体）

```jsx
{/* 红字金句（无底，最克制） */}
<Box style={{ alignItems: 'center', justifyContent: 'center' }}>
  <Text style={{ fontSize: 17, fontWeight: 'bold', color: '#C82829', textAlign: 'center' }}>
    金句正文，一句话收住全页论点
  </Text>
</Box>

{/* 浅蓝条（结论陈述） */}
<Box style={{ background: '#EDF4FC', border: '1px solid #B8D0EE', borderRadius: 4, paddingTop: 8, paddingBottom: 8, paddingLeft: 18, paddingRight: 18, alignItems: 'center' }}>
  <Text style={{ fontSize: 16, fontWeight: 'bold', color: '#124899', textAlign: 'center' }}>结论正文</Text>
</Box>

{/* 深蓝条（章节收尾，最强） */}
<Box style={{ background: '#0C3575', borderRadius: 4, paddingTop: 7, paddingBottom: 7, paddingLeft: 18, paddingRight: 18, alignItems: 'center' }}>
  <Text style={{ fontSize: 14.5, fontWeight: 'bold', color: '#FFFFFF', textAlign: 'center' }}>收尾正文</Text>
</Box>
```

## 10. 图表（原生柱状图，避免贴图）

```jsx
<Chart
  style={{ width: '100%', height: 344 }}
  chartType="barChart"
  barDirection="column"
  grouping="clustered"
  title="新口径 vs 旧口径（分）"
  titleColor="#124899"
  showLegend={true}
  showDataLabels={true}
  legendColor="#334155"
  axisColor="#475569"
  dataLabelColor="#162033"
  colors={['#124899', '#CBD5E1']}
  background="#FFFFFF"
  data={[
    ['采样点', '实测分', '估算分'],
    ['点位 A', 100, 100],
    ['点位 B', 62, 78],
  ]}
/>
```

**为什么用原生图表而不是贴图**：配色、字号、图例都能对齐母版，不会出现外部图片的白底/字体不一致。数据必须来自项目实测文件，不得虚构。

## 常见排版故障速查

| 报错 | 原因 | 改法 |
| --- | --- | --- |
| `zero-position` | SVG 在局部 Box 内绝对定位到 (0,0) | 把背景 SVG 提到 `<Slide>` 直属子元素，尺寸写满 1280×720 |
| `child-containment bottom+Npx` | 子块高度累加超过父容器 | 减少内层 padding 或 `lineHeight`；父容器 height 加上 2px 边框余量 |
| `text-clipped` | 表格单元格文字换行超出分配高度 | 精简到 6 字内 / 降字号到 12 / 增大表格总高 |
| `component-overlap` | 绝对定位元素压住流式元素 | 去掉绝对定位，改用 flex 布局 |
| `visual-vlm` 留白过多 | 内容没铺满内容区 | 加一条实证/口径说明，或把块间距按 space-between 重排 |
