"""
Demo：定义节点 —— 带参数节点（partial）与重试策略（RetryPolicy）

【功能】
  演示节点定义的两个进阶技巧：
  1) 用 functools.partial 给节点函数预绑定额外参数 param1/param2
  2) 给节点配置 RetryPolicy，网络超时/请求异常时自动重试（最多 3 次，指数退避）

【知识点】
  1. 节点函数：接收 state、返回状态更新字典
  2. functools.partial(process_node, param1=..., param2=...)：预先固定部分参数，适配节点签名
  3. RetryPolicy：max_attempts、initial_interval、backoff_factor、jitter、retry_on 指定重试异常
  4. add_node(..., retry_policy=retry_policy)：把重试策略挂到特定节点
  5. 注意：MyState 这里继承 StateGraph 属写法瑕疵，通常用 TypedDict（不影响本例运行演示）

【应用】
  节点调用外部 API/不稳定服务时，RetryPolicy 能自动重试提升鲁棒性；
  partial 让带配置的节点函数复用更方便。

【运行前提】
  需安装 langgraph、requests；无需连接模型或外部服务（重试逻辑仅演示配置）。
"""

from functools import partial

from langgraph.graph import StateGraph, START, END
from langgraph.types import RetryPolicy
from requests import RequestException


class MyState(StateGraph):
    process_data: dict


def input_node(state: MyState) -> MyState:
    print(state)
    return {"process_data": {"input": "input_value"}}


def process_node(state: MyState, param1: int, param2: str) -> MyState:
    print(state, param1, param2)
    return {"process_data": {"process": "process_value1111"}}


retry_policy = RetryPolicy(
    max_attempts=3,
    initial_interval=1,
    jitter=True,
    backoff_factor=2,
    retry_on=[TimeoutError, RequestException]
)

graph = StateGraph(MyState)
graph.add_node("input_node", input_node)
process_with_param = partial(process_node, param1=100, param2="test")
graph.add_node("process_node", process_with_param, retry_policy=retry_policy)
graph.add_edge(START, "input_node")
graph.add_edge("input_node", "process_node")
graph.add_edge("process_node", END)
app = graph.compile()
result = app.invoke({"process_data": {"state": 5}})
print(result)
