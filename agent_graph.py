import os
from typing import TypedDict, List
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun

load_dotenv()

class AgentState(TypedDict):
    topic: str
    research_data: str
    draft: str
    critique: str
    revision_count: int
    steps_log: List[str]

llm = ChatGroq(model_name="openai/gpt-oss-20b", temperature=0.3)
search_tool = DuckDuckGoSearchRun()

def researcher_node(state: AgentState):
    topic = state["topic"]
    log = state.get("steps_log", [])
    log.append(f"🔍 جستجو در وب درباره: «{topic}»...")
    
    try:
        results = search_tool.invoke(topic)
    except Exception as e:
        results = f"نتیجه‌ای از وب یافت نشد. پاسخ بر اساس دانش مدل تولید می‌شود. ({e})"
        
    return {"research_data": results, "steps_log": log}

def writer_node(state: AgentState):
    topic = state["topic"]
    research = state["research_data"]
    critique = state.get("critique", "")
    rev = state.get("revision_count", 0)
    log = state["steps_log"]
    
    if rev == 0:
        log.append("✍️ نوشتن پیش‌نویس اولیه گزارش بر اساس نتایج جستجو...")
        prompt = f"""تو یک محقق و نویسنده حرفه‌ای هستی. بر اساس اطلاعات زیر، یک گزارش جامع، ساختاریافته و دقیق درباره موضوع «{topic}» بنویس.
زبان پاسخ را مطابق زبان سوال کاربر (فارسی یا انگلیسی) انتخاب کن.

اطلاعات جمع‌آوری‌شده از وب:
{research}
"""
    else:
        log.append(f"🔄 بازنویسی و اصلاح گزارش (دور اصلاح شماره {rev})...")
        prompt = f"""گزارش قبلی را بر اساس بازخورد بازبین اصلاح و تکمیل کن.

موضوع: {topic}
اطلاعات وب: {research}
پیش‌نویس قبلی: {state['draft']}
بازخورد بازبین برای اصلاح: {critique}
"""
    response = llm.invoke(prompt)
    return {
        "draft": response.content,
        "revision_count": rev + 1,
        "steps_log": log
    }

def reviewer_node(state: AgentState):
    draft = state["draft"]
    log = state["steps_log"]
    log.append("🧐 بررسی کیفیت و جامعیت گزارش توسط گره بازبین...")
    
    prompt = f"""تو یک ویراستار سخت‌گیر هستی. متن زیر را بررسی کن. اگر متن ساختار مناسبی دارد، شفاف است و حداقل ۳ بخش یا نکته کلیدی مفید ارائه داده، فقط کلمه APPROVED را بنویس. در غیر این صورت، کوتاه توضیح بده چه چیزی کم دارد تا اصلاح شود.

متن:
{draft}
"""
    response = llm.invoke(prompt)
    return {"critique": response.content, "steps_log": log}

def should_continue(state: AgentState):
    critique = state["critique"]
    rev = state["revision_count"]
    
    if "APPROVED" in critique.upper() or rev >= 2:
        state["steps_log"].append("✅ گزارش نهایی تایید شد!")
        return "end"
    else:
        return "rewrite"

workflow = StateGraph(AgentState)

workflow.add_node("researcher", researcher_node)
workflow.add_node("writer", writer_node)
workflow.add_node("reviewer", reviewer_node)

workflow.set_entry_point("researcher")
workflow.add_edge("researcher", "writer")
workflow.add_edge("writer", "reviewer")

workflow.add_conditional_edges(
    "reviewer",
    should_continue,
    {
        "rewrite": "writer",
        "end": END
    }
)

app_graph = workflow.compile()