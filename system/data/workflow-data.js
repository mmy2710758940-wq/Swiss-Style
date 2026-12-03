/* 运行时状态工作流数据：对应课程资料中的 RUN STATE / STATE BUS 工作流图
   18 个状态卡（00–17）+ 20 个总线字段（s00–s19）+ 5 个阶段。 */
window.KDS_WORKFLOW_DATA = {
  title: '运行时状态工作流',
  subtitle: 'RUNTIME STATE FLOW · 18 NODES / 20 FIELD BUS',
  desc: '把一次知识蒸馏请求拆成 5 个阶段：输入状态 → 状态总线 → 解释决策 → 执行 → 结果。点击卡片查看字段含义，播放可回放状态从 IDLE 逐阶段推进。',
  stages: [
    { id: 0, num: '01', name: 'INPUT STATE', zh: '输入状态', color: '#32e3bc' },
    { id: 1, num: '02', name: 'STATE BUS', zh: '状态总线', color: '#a6ecff' },
    { id: 2, num: '03', name: 'INTERPRET', zh: '解释决策', color: '#497cff' },
    { id: 3, num: '04', name: 'EXECUTE', zh: '执行', color: '#9570ff' },
    { id: 4, num: '05', name: 'RESULTS', zh: '结果', color: '#35d9ff' }
  ],
  cards: [
    { id:'00', stage:0, title:'INPUT · USER QUERY', zh:'意图请求', color:'#32e3bc',
      desc:'用户原始请求的量化快照：长度、意图类别、历史轮次与优先级。',
      fields:[['query_chars',84,'numeric',84,'查询字符数'],['intent','research','text',null,'请求意图类别'],['history',4,'numeric',8,'历史对话轮次'],['priority',0.72,'ratio',1,'请求优先级']] },
    { id:'01', stage:0, title:'INPUT · CONTEXT', zh:'上下文材料', color:'#32e3bc',
      desc:'检索上下文：文档、记忆、相关度与会话标识。',
      fields:[['documents',8,'numeric',12,'注入文档数'],['memories',3,'numeric',6,'相关记忆数'],['relevance',0.86,'ratio',1,'上下文相关度'],['session','local_01','text',null,'会话标识']] },
    { id:'02', stage:0, title:'INPUT · TOOLS', zh:'工具清单', color:'#32e3bc',
      desc:'可用工具、权限、配额与授权状态。',
      fields:[['available',3,'numeric',5,'可用工具数'],['permissions',3,'numeric',5,'已授予权限数'],['quota',120,'numeric',200,'调用配额'],['authorized',true,'bool',null,'是否已授权']] },
    { id:'03', stage:0, title:'INPUT · POLICY', zh:'策略规则', color:'#32e3bc',
      desc:'执行策略：最低置信度、安全等级、阻断项与人工复核开关。',
      fields:[['min_confidence',0.85,'ratio',1,'最低置信度阈值'],['safety_level','strict','text',null,'安全等级'],['blocked',0,'numeric',3,'被策略阻断项'],['human_review',true,'bool',null,'是否需要人工复核']] },
    { id:'04', stage:0, title:'INPUT · ENVIRONMENT', zh:'运行环境', color:'#32e3bc',
      desc:'运行环境的语言、回放案例、随机种子与耗时。',
      fields:[['locale','zh-CN','text',null,'语言区域'],['replay_case','A','text',null,'回放案例编号'],['seed',2468,'numeric',9999,'随机种子'],['elapsed_ms',0,'numeric',2604,'已耗时（毫秒）']] },

    { id:'06', stage:2, title:'Q · CLASSIFY INTENT', zh:'意图识别', color:'#497cff',
      desc:'对请求做意图分类，输出类别、置信度、候选数与耗时。',
      fields:[['intent','—','text',null,'分类得到的意图'],['confidence',0,'ratio',1,'分类置信度'],['alternatives',3,'numeric',5,'候选意图数'],['elapsed_ms',0,'numeric',90,'识别耗时']] },
    { id:'07', stage:2, title:'Q · SELECT STRATEGY', zh:'策略选择', color:'#e56ed8',
      desc:'选择执行策略，给出计划步数、工具使用与置信度。',
      fields:[['selected','—','text',null,'选中的策略名'],['confidence',0,'ratio',1,'选择置信度'],['plan_steps',4,'numeric',6,'计划步数'],['tool_use',true,'bool',null,'是否使用工具']] },
    { id:'08', stage:2, title:'GATE · SAFETY', zh:'风险校验', color:'#32e3bc',
      desc:'安全门禁：比较风险分与阈值，决定是否放行、是否需复核。',
      fields:[['risk_score',0.08,'ratio',1,'风险分'],['threshold',0.85,'ratio',1,'放行阈值'],['allow',false,'bool',null,'是否放行'],['review_req',false,'bool',null,'是否需复核']] },
    { id:'09', stage:2, title:'PLAN · EXECUTE', zh:'执行编排', color:'#497cff',
      desc:'编排执行计划：步数、当前步、并行 worker 与就绪状态。',
      fields:[['plan_steps',4,'numeric',6,'计划步数'],['current',0,'numeric',4,'当前执行步'],['workers',4,'numeric',8,'并行 worker 数'],['state','ready','text',null,'编排状态']] },

    { id:'10', stage:3, title:'Q · RETRIEVE', zh:'语料检索', color:'#9570ff',
      desc:'从文献知识库检索：top_k、命中数、相关度与状态。',
      fields:[['top_k',8,'numeric',12,'返回条数'],['matched',0,'numeric',8,'命中文献数'],['relevance',0,'ratio',1,'检索相关度'],['state','idle','text',null,'检索状态']] },
    { id:'11', stage:3, title:'SCORE · RANK', zh:'评估排序', color:'#35d9ff',
      desc:'对检索结果评分排序：相关度、覆盖率、安全性与是否已排序。',
      fields:[['relevance',0,'ratio',1,'相关度评分'],['coverage',0,'ratio',1,'覆盖率'],['safety',0.92,'ratio',1,'安全性评分'],['ranked',0,'bool',null,'是否完成排序']] },
    { id:'12', stage:3, title:'GATE · TOOLS', zh:'执行门控', color:'#9570ff',
      desc:'工具门控：置信度阈值比较、是否允许调用与路由。',
      fields:[['confidence',0,'ratio',1,'门控置信度'],['threshold',0.85,'ratio',1,'放行阈值'],['allowed',false,'bool',null,'是否允许调用'],['route','pending','text',null,'路由目标']] },
    { id:'13', stage:3, title:'LLM · GENERATE', zh:'内容生成', color:'#e56ed8',
      desc:'内容生成阶段：进度、token 数、变体与状态。',
      fields:[['progress',0,'ratio',1,'生成进度'],['tokens',0,'numeric',1860,'已生成 token'],['variant','local_demo','text',null,'生成变体'],['state','idle','text',null,'生成状态']] },

    { id:'14', stage:4, title:'RESULT · ANSWER', zh:'回答结果', color:'#32e3bc',
      desc:'最终回答：字数、引用数、置信度与状态。',
      fields:[['characters',0,'numeric',1240,'回答字数'],['citations',0,'numeric',9,'引用条数'],['confidence',0,'ratio',1,'答案置信度'],['status','pending','text',null,'结果状态']] },
    { id:'15', stage:4, title:'RESULT · ACTION', zh:'执行结果', color:'#35d9ff',
      desc:'工具动作结果：调用数、执行数、阻断数与状态。',
      fields:[['tool_calls',0,'numeric',3,'工具调用数'],['executed',0,'numeric',3,'成功执行数'],['blocked',0,'numeric',1,'被阻断数'],['status','pending','text',null,'结果状态']] },
    { id:'16', stage:4, title:'RESULT · MEMORY', zh:'状态归档', color:'#9570ff',
      desc:'记忆归档：记录数、版本、是否挂载与状态。',
      fields:[['records',0,'numeric',6,'归档记录数'],['version',1,'numeric',3,'记忆版本'],['attached',false,'bool',null,'是否已挂载'],['status','pending','text',null,'结果状态']] },
    { id:'17', stage:4, title:'RESULT · FEEDBACK', zh:'反馈与审核队列', color:'#35d9ff',
      desc:'反馈与审核：评分、复核队列、决策与状态。',
      fields:[['rating',0,'ratio',5,'用户评分'],['review_queue',0,'numeric',2,'待复核数'],['decision','—','text',null,'审核决策'],['status','pending','text',null,'结果状态']] }
  ],
  bus: ['query.intent','query.chars','ctx.docs','ctx.relevance','tools.avail','tools.auth','policy.min_conf','policy.safety','env.locale','env.seed','intent.class','strategy.sel','gate.risk','plan.steps','retrieve.hits','retrieve.rel','score.rank','tools.gate','gen.progress','result.status'],
  /* 每个阶段推进时，该阶段卡的字段变为 run 值；未到达阶段保持 idle 值 */
  runValues: {
    '00':[84,'research',4,0.72], '01':[8,3,0.86,'local_01'], '02':[3,3,120,true], '03':[0.85,'strict',0,true], '04':['zh-CN','A',2468,2604],
    '06':['research',0.91,3,90], '07':['retrieve_rank',0.88,4,true], '08':[0.08,0.85,true,false], '09':[4,4,4,'done'],
    '10':[8,8,0.89,'done'], '11':[0.92,0.78,0.92,true], '12':[0.9,0.85,true,'llm'], '13':[1,1860,'local_demo','done'],
    '14':[1240,9,0.93,'done'], '15':[3,3,1,'done'], '16':[6,3,true,'done'], '17':[4.5,0,'approved','done']
  }
};
