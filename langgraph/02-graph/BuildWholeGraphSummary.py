"""
Demo：链式调用构建完整图（Build Whole Graph）

【功能】
  演示用链式（链式方法调用）方式一次性构建三节点图：
  input_node → process_node → output_node，展示与逐步 add_node/add_edge 等价的紧凑写法。

【知识点】
  1. 链式构建：StateGraph(...).add_node(...).add_edge(...).compile() 连续调用
  2. CompiledStateGraph 类型注解：标注 app 为编译后的图对象
  3. 状态字段 process_data 是 dict：节点返回 {"process_data": {...}} 更新状态
  4. 每个节点用 state.get(...) 读取当前状态并打印执行过程
  5. 对比 LangGraphHello 的逐步构建：链式写法更简洁，适合固定结构

【应用】
  掌握两种建图风格（逐步式 / 链式），链式写法在代码组织中更紧凑，
  常见于示例和中小型图的定义。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from langgraph.graph import StateGraph, START, END
from langgraph.graph.state import CompiledStateGraph
from typing import TypedDict

class GraphState(TypedDict):
    process_data: dict

def input_node(state: GraphState) -> dict:
    print(f"input_node节点执行，结果：{state.get('process_data')}")
    return {"process_data": {"input": "input_value"}}

def process_node(state: GraphState) -> dict:
    print(f"process_node节点执行，结果：{state.get('process_data')}")
    return {"process_data": {"process": "process_value1111"}}

def output_node(state: GraphState) -> dict:
    print(f"process_node节点执行，结果：{state.get('process_data')}")
    return {"process_data": state.get("process_data")}

app: CompiledStateGraph = (
    StateGraph(GraphState)
    .add_node("input_node", input_node)
    .add_node("process_node", process_node)
    .add_node("output_node", output_node)
    .add_edge(START, "input_node")
    .add_edge("input_node", "process_node")
    .add_edge("process_node", "output_node")
    .add_edge("output_node", END)
    .compile()
)

result = app.invoke({"process_data": {"name":"测试数据","value":123456}})
print(result)

