## 项目简介

TravelAgent 是一个多技能智能助手项目，用户输入travel prompt例如天气、高铁票、行程规划、酒店等触发对应mcp技能。
项目提供了两种不同的实现方式：
1. **Skills 架构实现**（基于 [skills_agent.py]）
2. **DeepAgent架构实现**（基于 [multi_agent.py]）

langchain 实现了类似Claude Skills架构，skills 架构的特点是渐进式披露，解决了传统Agent一次性暴露所有工具导致的"工具过多降智"问题。
deepagent 架构是LangChain的扩展，deepagent的特点是工具即服务，解耦很清楚，架构相对简单。
两种实现均基于 LangChain 构建，LangGraph启动本地Agent server，由LangSmith studio 快速调试验证。



## 目录结构
``` 
travelAgent/
├── skills_list.py          # 技能定义文件（Skills 架构专用）
├── skills_agent.py         # Skills 架构核心逻辑
├── multi_agent.py          # DeepAgent 架构核心逻辑
├── mcp_tool_config.py      # MCP 服务器配置文件
├── .env                    # 环境变量配置文件
└── README.md               # 项目说明文档

``` 


## 实现详解

### 1. Skills 架构实现

#### 核心组件
- **[SkillState]**：管理技能加载状态。
- **[SkillMiddleware]**：动态工具加载和系统提示更新。
- **[load_skill]**：工具函数，用于加载指定技能。
- **[create_skills_based_agent()]**：创建基于 Skills 架构的智能体。

#### 工作流程
1. 初始仅暴露 [load_skill] 工具。
2. 用户请求触发技能加载，通过中间件动态注入对应工具。
3. 技能加载后，系统提示更新，智能体可调用新工具完成任务。
agent skills 架构的关键是系统提示词、SKILLS列表、工具映射三者必须保持名称完全一致，首先将prompt 拆分成子需求，再按需加载对应的技能。


#### 调试-- langgraph dev
![./pic/WXWorkCapture_17701973268763.png](./pic/WXWorkCapture_17701973268763.png)
agent skill 会根据prompt重新加载技能

---

### 2. DeepAgent 架构实现

#### 核心组件
- **主协调智能体**：分析用户请求并分配任务给子智能体。
- **子智能体**：
  - `gaode_assistant`：处理高德地图相关任务。
  - `railway_assistant`：处理铁路查询相关任务。
  - `weather_assistant`：处理天气查询相关任务。
- **[create_my_agent()]**：创建基于 DeepAgent 架构的智能体。

#### 工作流程
1. 主智能体接收用户请求，分析关键词和意图。
2. 根据任务类型，将请求转发给对应的子智能体。
3. 子智能体独立处理任务并返回结果。
4. 主智能体整合各子智能体的回复，形成最终答案。
DeepAgent 各个子智能体专注于各自领域，互不干扰，架构简单。

#### 调试

![./pic/WXWorkCapture_17701979813718.png](./pic/WXWorkCapture_17701979813718.png)
主智能体会根据prompt进行任务拆解和分配

![./pic/WXWorkCapture_17701979259249.png](./pic/WXWorkCapture_17701979259249.png)
子智能体会根据prompt执行任务

---

## 快速开始

### 公共步骤
1. 安装依赖：
   ```bash
   pip install langgraph langchain langchain-core langchain-mcp-adapters python-dotenv
