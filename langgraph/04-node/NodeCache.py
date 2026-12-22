"""
Demo：节点缓存（CachePolicy + InMemoryCache）

【功能】
  演示给耗时节点加缓存：expensive_node 模拟耗时 3 秒的计算，
  配置 CachePolicy(ttl=8) 后，相同输入第二次执行直接命中缓存快速返回。

【知识点】
  1. CachePolicy(ttl=8)：节点缓存策略，ttl 为缓存有效期（秒）
  2. add_node(..., cache_policy=...)：把缓存挂到指定节点
  3. InMemoryCache：编译图时传入的内存缓存后端
  4. builder.compile(cache=InMemoryCache())：启用缓存
  5. set_entry_point / set_finish_point：另一种指定起止点的方法（等价于 START/END 边）
  6. 缓存键：基于节点输入，相同输入命中缓存

【应用】
  对昂贵或重复的节点计算（大模型调用、复杂检索）加缓存能显著降低延迟和成本；
  ttl 控制数据新鲜度，是性能优化常用手段。

【运行前提】
  需安装 langgraph；无需连接模型或外部服务。
"""

import time
from typing import TypedDict

from langgraph.cache.memory import InMemoryCache
from langgraph.graph import StateGraph
from langgraph.types import CachePolicy


class MyState(TypedDict, total=False):
    x: int
    result: int

def expensive_node(state: MyState) -> MyState:
    time.sleep(3)
    return { "result": state["x"] * 2 }

builder = StateGraph(MyState)
builder.add_node("expensive_node", expensive_node, cache_policy=CachePolicy(ttl=8))
builder.set_entry_point("expensive_node")
builder.set_finish_point("expensive_node")
app = builder.compile(cache=InMemoryCache())
print("第一次执行（无缓存，耗时3秒）")
print(app.invoke({"x":5}))
print("第二次执行（有缓存，快速返回）")
print(app.invoke({"x":5}))
