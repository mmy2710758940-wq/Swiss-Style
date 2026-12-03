# KDS · Swiss Style 知识蒸馏工作台

基于本仓库 24 篇「国际主义 / 瑞士平面设计风格」文献 Markdown，搭建的人文社科知识蒸馏系统原型。遵循《知识蒸馏系统搭建手册》的核心契约，并参考 AURORA 极光工作台的视觉语言与 COPYS 知识图谱的交互模式。

## 打开方式

直接双击 `index.html` 即可离线运行（D3 与数据均已本地内置，无需联网、无需服务器）。也可用任意静态服务器托管。

## 系统包含

| 视图 | 内容 |
|---|---|
| 总览 | 统计指标、9 步蒸馏流水线、类型分布、八条原则、有效性说明 |
| 知识元图谱 | **散点式动态力导向图**：节点光晕呼吸、关系流动光点、拖拽、缩放平移、类型筛选、搜索、邻接高亮、详情侧栏、时间轴演化回放 |
| 运行工作流 | **知识库驱动的运行时状态流**：沿用课程参考图的 5 阶段骨架（INPUT STATE → STATE BUS → INTERPRET → EXECUTE → RESULTS），但字段值全部由本知识库统计派生（24 文献 / 46 KU / 56 关系 / 682 图片 / 置信度分布 / 校验错误数），不是示例数字。17 张状态卡 + 20 字段总线，104 条流动曲线带光点；点击卡片看字段 IDLE/RUN 双值、关联总线与**知识库映射**（知识元/文献可点击跳转到图谱与来源登记）；播放/单步/复位回放状态机；滚轮缩放、按钮缩放/适配、空白处拖拽平移 |
| 知识结构 | KU → Topic(9) → Theme(5) → Dimension(3) → Domain(3) 五层涌现结构，多对多网状 |
| 来源登记 | 24 篇文献、独立性分组、KU 引用数 |
| 标准与门禁 | 分类判定顺序、证据状态派生、关系门禁、机械检查结果 |

## 数据规模

- **46 个知识元**：人物 12 / 机构 6 / 术语 5 / 观念 6 / 作品 4 / 出版物 3 / 事件 4 / 文化运动 6
- **56 条关系**：受控谓词，禁用泛关联，域/值域匹配
- **24 个来源**：全部来自本仓库 `markdown/`，每条知识元带可回溯的行号定位与原文引文
- **证据状态**：全部 `source_backed`（单源封顶）；置信度 high 8 / medium 28 / low 10

## 目录结构

```
system/
├── index.html                 单页工作台（视觉 + 交互）
├── data/
│   ├── knowledge-units.json   语义数据源（Agent 撰写，唯一事实源）
│   ├── graph-data.js          前端可直接加载的图谱数据（window.KDS_GRAPH_DATA）
│   ├── graph.json             派生图谱数据
│   └── workflow-data.js       知识库驱动的工作流数据（window.KDS_WORKFLOW_DATA；{ref:...} 由 graph.json 统计解析）
├── scripts/
│   └── build.py               机械派生：统计/校验/索引（不判语义）
├── vendor/
│   └── d3.v7.9.0.min.js       本地 D3（离线可用，含 LICENSE）
└── README.md
```

## 语义 / 机械边界

遵循手册铁律「Agent 做语义，脚本做机械」：

- `knowledge-units.json` 的类型、关系、结构由语义判读写入，不由脚本生成；
- `build.py` 只做统计汇总、端点校验、来源绑定校验与图谱派生，退出码 0 表示机械检查通过；
- 机械通过不等于语义正确；证据为单源的知识元已诚实降级为 `source_backed`，未冒充独立核实。

## 重新构建

```bash
python scripts/build.py
# 然后同步 graph.json 到 graph-data.js：
python -c "import json;d=json.load(open('data/graph.json',encoding='utf-8'));open('data/graph-data.js','w',encoding='utf-8').write('window.KDS_GRAPH_DATA='+json.dumps(d,ensure_ascii=False,separators=(',',':'))+';\n')"
```

## 局限

- 4 篇扫描件经 OCR 转写，个别字词可能有误差；引文用于定位与核对，正式引用请核对原 PDF。
- 时间轴以知识元代表对象的年份作演化轴，为教学演示性质，非严格考证时间线。
- 本系统为课程原型，未接入外部权威库做独立核验；如需升级到 `partially_verified` 需补足独立来源并重新判读。
