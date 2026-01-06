from __future__ import annotations
import streamlit as st
import pandas as pd

from agents.data_cleaning import clean_dataframe    
from graph.flow import build_graph, prepare_duckdb_from_df


st.set_page_config(page_title="Retail Insights Assistant", layout="wide", initial_sidebar_state="expanded", page_icon="🛍️")

st.title("Retail Insights Assistant 🛍️")

with st.sidebar:
    st.header("📂 Data Upload")
    st.caption("Upload a CSV to analyze")

    uploaded = st.file_uploader("Upload sales CSV", type=["csv"])

    mode = st.radio(
    "Select Mode",
    ["Conversational Q&A", "Summarization"],
    horizontal=True
    )

    st.divider()
    st.caption("Supported:")
    st.markdown(
        """
        - CSV files  
        - Automatic type inference  
        - Conversational + summary insights  
        """
    )



if "chat" not in st.session_state:
    st.session_state.chat = []

if uploaded is None:
    st.info("Upload a CSV to start.")
    st.stop()

df = pd.read_csv(uploaded)
df = clean_dataframe(df)

with st.expander("🔍 Preview data (first 20 rows)", expanded=False):
    st.dataframe(df.head(20), use_container_width=True, hide_index=True)

    st.caption("Detected column types:")
    st.json({col: str(dtype) for col, dtype in df.dtypes.items()})


graph = build_graph()
con, column_mapping = prepare_duckdb_from_df(df)
columns = list(column_mapping.values())


st.divider()
st.subheader("Chat")

if mode == "Conversational Q&A":
    question = st.chat_input("Ask a question about the sales data...")
    for item in st.session_state.chat:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])

else:
    question = None

if mode == "Summarization":
    from agents.summarization_agent import summarize_dataframe

    if st.button("Generate Summary"):
        with st.spinner("Generating summary..."):
            summary = summarize_dataframe(df)
            st.success("Summary generated")
            st.markdown(summary)
    st.stop()

if question:
    st.session_state.chat.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # Inject duckdb con into state for extract node
            state = {
                "question": question,
                "df_columns": columns,
                "_duckdb_con": con,
            }
            assert "question" in state
            assert "df_columns" in state
            assert "_duckdb_con" in state

            out = graph.invoke(state)

            answer = out.get("answer", "I couldn't generate an answer.")
            st.markdown(answer)

            with st.expander("Debug (intent / sql / rows)"):
                st.json(out.get("intent", {}))
                st.code(out.get("sql", ""), language="sql")
                st.json(out.get("rows", []))

    st.session_state.chat.append({"role": "assistant", "content": answer})
