"""
Purpose: Reusable UI component to display stylized KPI metrics.
Dependencies: streamlit
"""
import streamlit as st

def render_metric(title, value, prefix="", suffix="", delta=None, help=None, delta_color="off"):
    """
    Renders a standard Streamlit metric card.
    In a fully custom UI, this could be replaced with HTML/CSS.
    """
    formatted_value = f"{prefix}{value}{suffix}"
    st.metric(label=title, value=formatted_value, delta=delta, delta_color=delta_color, help=help)

def render_insights_box(insight_text, type="info"):
    """
    Renders a professional insight callout box.
    """
    if type == "info":
        st.info(f"💡 **Automated Insight:** {insight_text}")
    elif type == "warning":
        st.warning(f"⚠️ **Risk Alert:** {insight_text}")
    elif type == "success":
        st.success(f"📈 **Growth Opportunity:** {insight_text}")
