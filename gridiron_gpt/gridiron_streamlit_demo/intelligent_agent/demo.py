"""Streamlit demonstration of the intelligent DFS agent."""

from pathlib import Path

import pandas as pd
import streamlit as st

from coordinator import IntelligentCoordinator


st.set_page_config(
    page_title="GridironGPT | Intelligent Agent",
    page_icon="🏈",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent


@st.cache_resource
def get_agent():
    return IntelligentCoordinator(
        db_path=BASE_DIR / "agent_memory.db"
    )


agent = get_agent()

st.title("GridironGPT")
st.subheader("Intelligent DFS Process Automation Agent")

st.caption(
    "ITAI 2376 — Deep Learning Final Project"
)

st.info(
    "Educational demonstration using synthetic player data. "
    "No live contests or financial transactions."
)

with st.sidebar:

    st.header("Agent Architecture")

    st.markdown("""
    - Local Qwen 3.5 LLM
    - Planning Agent
    - SQLite Memory
    - Reinforcement Learning
    - MILP Optimization
    - Safety Validation
    - Human Feedback
    """)

    st.header("Safety Boundaries")

    for boundary in agent.safety.get_boundaries():
        st.write("•", boundary)

    st.header("Learning Policy")

    st.write("Epsilon-greedy multi-armed bandit")
    st.write("Exploration rate: 15%")


request = st.text_area(
    "Enter your request",
    value=(
        "Build a balanced fantasy football "
        "lineup for week 10 of 2025."
    ),
    height=100
)

if st.button(
    "Execute Agent",
    type="primary",
    use_container_width=True
):

    with st.spinner("Planning and executing request..."):
        st.session_state["result"] = agent.run(request)


result = st.session_state.get("result")

if result is not None:

    if result.error:
        st.error(result.error)

    else:

        st.header("Execution Plan")
        st.json(result.plan)

        st.write(
            "**Selected strategy:**",
            result.strategy
        )

        if result.lineup is not None:

            st.header("Recommended Lineup")

            salary = result.lineup["Salary"].sum()
            points = result.lineup[
                "Projected Points"
            ].sum()

            c1, c2, c3 = st.columns(3)

            c1.metric("Total Salary", f"${salary:,.0f}")
            c2.metric("Remaining Salary", f"${50000-salary:,.0f}")
            c3.metric("Projected Points", f"{points:.2f}")

            st.dataframe(
                result.lineup[
                    [
                        "Slot",
                        "Player",
                        "Position",
                        "Team",
                        "Salary",
                        "Projected Points"
                    ]
                ],
                hide_index=True,
                use_container_width=True
            )

            st.success(
                "All implemented lineup constraints satisfied."
            )

            st.header("Human Feedback")

            if not result.feedback_recorded:

                left, right = st.columns(2)

                if left.button(
                    "Accept Recommendation",
                    use_container_width=True
                ):
                    agent.submit_feedback(result, True)
                    st.rerun()

                if right.button(
                    "Reject Recommendation",
                    use_container_width=True
                ):
                    agent.submit_feedback(result, False)
                    st.rerun()

            else:
                st.success("Feedback recorded in persistent memory.")

        if result.player_analysis is not None:

            st.header("Player Analysis")

            st.dataframe(
                result.player_analysis,
                hide_index=True,
                use_container_width=True
            )

    st.header("Agent Execution Audit Trail")

    st.dataframe(
        pd.DataFrame(result.events),
        hide_index=True,
        use_container_width=True
    )


st.divider()

st.header("Reinforcement Learning Dashboard")

stats = pd.DataFrame.from_dict(
    agent.get_learning_stats(),
    orient="index"
)

stats.index.name = "Strategy"

st.dataframe(
    stats,
    use_container_width=True
)

st.bar_chart(stats["average_reward"])

with st.expander("Persistent Feedback History"):

    history = agent.memory.get_history()

    if history:
        st.dataframe(
            pd.DataFrame(history),
            hide_index=True,
            use_container_width=True
        )
    else:
        st.write("No feedback recorded yet.")
