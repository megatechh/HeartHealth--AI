import plotly.express as px
import streamlit as st

BLUES = ["#0B2A5B", "#1D5FD6", "#7FA9EE", "#C5D9F8"]

def show(fig, title):
    fig.update_layout(title=title, height=340, margin=dict(l=10, r=10, t=45, b=10),
                      paper_bgcolor="white", plot_bgcolor="white", font_color="#0B2247")
    st.plotly_chart(fig, width="stretch")

def bar(x, y, title, horizontal=False):
    fig = px.bar(x=y if horizontal else x, y=x if horizontal else y, orientation="h" if horizontal else "v",
                 color_discrete_sequence=[BLUES[1]], labels={"x": "", "y": ""})
    show(fig, title)

def donut(names, values, title):
    show(px.pie(names=names, values=values, hole=.65, color_discrete_sequence=BLUES), title)

def heatmap(z, title, x=None, y=None):
    fig = px.imshow(z, x=x, y=y, text_auto=".2f" if len(z) < 5 else False,
                    color_continuous_scale="Blues", aspect="auto")
    show(fig, title)
