"""
Demo：时间旅行（Time Travel）—— 查看历史状态并分叉重跑

【功能】
  演示时间旅行：先运行一个四节点“写故事”图并查看历史检查点，
  然后选中某个历史状态、用 update_state 修改其中的角色（改成“会飞的龙”），
  从该状态分叉重新执行，得到不同的故事结局。

【知识点】
  1. InMemorySaver + thread_id：保存检查点，uuid 生成唯一线程
  2. get_state_history(config)：列出所有历史检查点（每个节点执行后一个）
  3. state.next / state.values / state.config：查看检查点的下一节点、状态值、配置
  4. update_state(state2.config, values={...})：从历史状态修改数据，返回一个新配置
  5. app.invoke(None, config=new_config)：从修改后的历史状态分叉继续执行
  6. 时间旅行：回到过去某点、改变数据、重跑出不同结果

【应用】
  时间旅行用于“假设分析”、纠错重跑、A/B 对比不同决策分支，
  是 LangGraph 检查点机制的高级特性，适合需要回溯和探索的 AI 应用。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

from typing import TypedDict
import uuid
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import StateGraph, START, END


class StoryState(TypedDict, total=False):
    character: str  # 角色
    setting: str    # 场景
    plot: str       # 情节
    ending: str     # 结尾

def create_character(state: StoryState):
    print("执行节点：create_character")
    mock_character = "一只会说话的猫"
    return { "character": mock_character }


def set_setting(state: StoryState):
    print("执行节点：create_character")
    mock_setting = "在一个神秘的图书馆"
    return { "setting": mock_setting }


def develop_plot(state: StoryState):
    print("执行节点：develop_plot")
    character = state.get("character", "未知角色")
    setting = state.get("setting", "未知场景")
    mock_plot = f"{character}在{setting}发现了一本会发光的书"
    return { "plot": mock_plot }


def write_ending(state: StoryState):
    print("执行节点：write_ending")
    ending = state.get("plot", "未知剧情")
    return { "ending": ending }

builder = StateGraph(StoryState)
builder.add_node("create_character", create_character)
builder.add_node("set_setting", set_setting)
builder.add_node("develop_plot", develop_plot)
builder.add_node("write_ending", write_ending)
builder.add_edge(START, "create_character")
builder.add_edge("create_character", "set_setting")
builder.add_edge("set_setting", "develop_plot")
builder.add_edge("develop_plot", "write_ending")
builder.add_edge("write_ending", END)
app = builder.compile(checkpointer=InMemorySaver())
print("生成第一个故事")
config1 = { "configurable": { "thread_id": str(uuid.uuid4()) } }
story1 = app.invoke({}, config=config1)
print(story1)
print("查看第一个故事的历史状态")
state1 = list(app.get_state_history(config1))
for i, state in enumerate(state1):
    print(f"{i}，下一个节点： {state.next}")
    print(f"检查ID： {state.config['configurable']['thread_id']}")
    print(f"状态值：{state.values}")
    print()

state2 = state1[2]
print(f"选中的状态：{state2.next}")
print(f"选中的状态值：{state2.values}")
new_config = app.update_state(state2.config, values={"character":"一只会飞的龙"})
story2 = app.invoke(None, config=new_config)
print(story2)
