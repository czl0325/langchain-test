"""
Demo：Command API —— 同时更新状态与跳转节点（多 Agent 路由）

【功能】
  演示用 Command 在一个节点里同时“更新状态 + 指定跳转目标”：
  decision_agent 根据用户输入内容决定跳到 math_agent 或 translate_agent，
  各子 Agent 用 Command 更新消息并 goto=END；用交互式循环演示路由。

【知识点】
  1. Command(update=..., goto=...)：节点返回值，同时更新状态并控制流程跳转
  2. goto：指定下一个节点名或 END，实现编程式路由
  3. update：状态更新字典，像普通节点返回值一样合并
  4. decision_agent：读取最后一条消息做关键词判断，路由到不同 Agent
  5. 多 Agent 模式：decision 作调度器，math/translate 作专职 Agent
  6. MemorySaver + thread_id：保存会话状态，支持交互式多轮

【应用】
  Command 是构建“ supervisor（主管）多智能体”架构的关键，
  让一个节点能动态决定把控制权交给谁，比静态条件边更灵活。

【运行前提】
  需安装 langgraph；无需连接模型；运行时输入含“数学/计算/翻译”的文本观察路由。
"""

from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command
from langgraph.checkpoint.memory import MemorySaver


class MyState(TypedDict, total=False):
    messages: Annotated[list, lambda x, y: x + y]
    current_agent: str

def math_agent(state: MyState) -> Command:
    print("[数学代理] 执行计算任务")
    return Command(
        update={"messages": [("assistant", "计算结果=4")], "current_agent": "math_agent"},
        goto=END
    )

def translate_agent(state: MyState) -> Command:
    print("[翻译代理] 执行翻译任务")
    return Command(
        update={"messages": [("assistant", "翻译结果：你好")], "current_agent": "translate_agent"},
        goto=END
    )

def decision_agent(state: MyState) -> Command:
    messages = state.get("messages", [])
    if not messages:
        return Command(update={"messages": [("system", "等待用户输入")]}, goto=END)
    
    last_message = messages[-1]
    last_content = last_message[1] if isinstance(last_message, tuple) else last_message.content
    print(f"[决策代理] 收到消息：{last_content}")
    
    if "数学" in last_content or "计算" in last_content:
        print("[决策代理] 路由到数学代理")
        return Command(update={"current_agent": "decision_agent"}, goto="math_agent")
    elif "翻译" in last_content:
        print("[决策代理] 路由到翻译代理")
        return Command(update={"current_agent": "decision_agent"}, goto="translate_agent")
    else:
        print("[决策代理] 未识别任务，结束")
        return Command(goto=END)


graph = StateGraph(MyState)
graph.add_node("decision_agent", decision_agent)
graph.add_node("math_agent", math_agent)
graph.add_node("translate_agent", translate_agent)
graph.add_edge(START, "decision_agent")

memory = MemorySaver()
app = graph.compile(checkpointer=memory)

config = {"configurable": {"thread_id": "1"}}
print("=== 命令路由由演示 ===")
print("输入包含'数学'或'计算'会路由到数学代理")
print("输入包含'翻译'会路由到翻译代理")
print("输入 'quit' 退出\n")

while True:
    input_value = input("你: ").strip()
    if input_value.lower() == "quit":
        print("再见！")
        break
    if not input_value:
        continue
    
    result = app.invoke({"messages": [("user", input_value)]}, config)
    last_msg = result["messages"][-1]
    if isinstance(last_msg, tuple):
        print(f"结果: {last_msg[1]}\n")
    else:
        print(f"结果: {last_msg.content}\n")
