# KDS · Swiss Style 知识蒸馏工作台

基于本仓库 24 篇「国际主义 / 瑞士平面设计风格」文献 Markdown，搭建的人文社科知识蒸馏系统原型。遵循《知识蒸馏系统搭建手册》的核心契约，并参考 AURORA 极光工作台的视觉语言与 COPYS 知识图谱的交互模式。

## 打开方式

直接打开 `index.html` 即可离线运行：D3、图谱数据和工作流数据都已内联在这一个 HTML 里，不依赖同目录的 `data/` 或 `vendor/`，所以从聊天预览、单文件副本或任意路径打开都不会出现「数据未加载」。需要修改页面时编辑 `index.modular.html`，再运行 `python scripts/bundle.py` 重新生成 `index.html`。

## 系统包含

| 视图 | 内容 |
|---|---|
| 内容与工作流总览 | 一页展示知识内容（统计指标、知识类型分布、KU→Topic→Theme→Dimension→Domain 结构、中心知识元）与工作流总览（5 阶段 / 17 状态卡 / 20 总线字段），并提供进入运行工作流与运行记录的入口；不展开蒸馏过程 |
| 知识元图谱 | **散点式动态力导向图**：节点光晕呼吸、关系流动光点、拖拽、缩放平移、类型筛选、搜索、邻接高亮、详情侧栏、时间轴演化回放 |
| 运行工作流 | **知识库驱动的运行时状态流**：沿用课程参考图的 5 阶段骨架（INPUT STATE → STATE BUS → INTERPRET → EXECUTE → RESULTS），但字段值全部由本知识库统计派生（24 文献 / 85 KU / 125 关系 / 682 图片 / 置信度分布 / 校验错误数），不是示例数字。17 张状态卡 + 20 字段总线，104 条流动曲线带光点；点击卡片看字段 IDLE/RUN 双值、关联总线与**知识库映射**（知识元/文献可点击跳转到图谱与来源登记）；播放/单步/复位回放状态机；滚轮缩放、按钮缩放/适配、空白处拖拽平移 |
| 运行记录 | **演示运行档案**（参考课程截图结构，内容为本知识库的本地演示）：6 条运行记录，统计条 + ID/工作流搜索 + 状态筛选 + 可展开详情（含知识元/文献跳转），「回放」把工作流视图推进到该记录标注的阶段；明确标注非真实服务器历史、审核未通过 |
| 知识结构 | KU → Topic(9) → Theme(5) → Dimension(3) → Domain(3) 五层涌现结构，多对多网状 |
| 来源登记 | 24 篇文献、独立性分组、KU 引用数 |

## 数据规模

- **85 个知识元**：人物 20 / 机构 10 / 术语 8 / 观念 17 / 作品 10 / 出版物 3 / 事件 7 / 文化运动 10
- **125 条关系**：受控谓词，禁用泛关联，域/值域匹配；机械校验 0 错误端点、0 错误来源绑定
- **24 个来源**：全部来自本仓库 `markdown/`，每条知识元带可回溯的行号定位与原文引文
- **证据状态**：全部 `source_backed`（单源封顶）；置信度 high 37 / medium 38 / low 10
- **第二轮挖掘**：补充格罗皮乌斯、莫霍利-纳吉、保罗·兰德、索尔·巴斯、柳宗悦、田中一光、赫伯特·马特等人物，视觉识别系统、信息可视化、系统化、留白、机器美学等术语/观念，Univers、SK 4、瑞士联邦铁路时钟、巴塞尔工业博览会等作品，以及日本/中国在地重构专题；同时修正来源 S23 的重复登记

## 目录结构

```
system/
├── index.html                 单页工作台成品（D3 + 数据全部内联，单文件即可打开）
├── index.modular.html         可编辑源码（外链 data/ 与 vendor/，需 bundle 后才生效）
├── data/
│   ├── knowledge-units.json   语义数据源（Agent 撰写，唯一事实源）
│   ├── graph-data.js          前端可直接加载的图谱数据（window.KDS_GRAPH_DATA）
│   ├── graph.json             派生图谱数据
│   └── workflow-data.js       知识库驱动的工作流数据（window.KDS_WORKFLOW_DATA；{ref:...} 由 graph.json 统计解析）
├── scripts/
│   ├── build.py               机械派生：统计/校验/索引（不判语义）
│   └── bundle.py              把 index.modular.html 与数据/D3 内联打包成 index.html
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
