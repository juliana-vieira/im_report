import plotly.express as px
import pandas as pd

def tickets_chart(df):

    ordem_categorias = ['ACTION', 'TO', 'RFO']

    df = df.groupby(by = ['agent', 'category'], as_index = False)[['ticket_number']].count()

    fig = px.bar(df, 
                x='agent', 
                y='ticket_number', 
                color='category',
                category_orders={'category': ordem_categorias},
                barmode='group',
                height = 500,
                color_discrete_sequence=px.colors.qualitative.Vivid,
                text="category")
    
    fig.update_traces(textposition='outside', textfont_size=14)

    fig.update_layout(
        title = 'Tickets distribution',
        title_font_size=20,  
        xaxis_title_font_size=16,
        yaxis_title_font_size=16,
        showlegend=False
    )

    fig.update_xaxes(
        tickfont=dict(size=14),
        title_text = 'Agent'
    )

    fig.update_yaxes(
        tickfont=dict(size=14),
        title_text = None
    )

    return fig

def carriers_chart(df):

    df = df.groupby(by = ['carrier_name'], as_index = False)[['ticket_number']].count().sort_values(by = 'ticket_number')

    fig = px.bar(df.tail(10), 
                y='carrier_name', 
                x='ticket_number', 
                height = 500,
                color_discrete_sequence=px.colors.qualitative.Vivid,
                orientation='h')
    
    fig.update_layout(
        title = 'Tickets by Carrier',
        title_font_size=20,  
        xaxis_title_font_size=16,
        yaxis_title_font_size=16,
        showlegend=False
    )

    fig.update_xaxes(
        tickfont=dict(size=14),
        title_text = 'Tickets'
    )

    fig.update_yaxes(
        tickfont=dict(size=14),
        title_text = 'Carrier Name'
    )

    return fig

def categories_chart(df):

    ordem_categorias = ['ACTION', 'TO', 'RFO']

    df = df.groupby(by = ['category'], as_index = False)[['ticket_number']].count().sort_values(by = 'ticket_number')

    fig = px.pie(df, 
                 values='ticket_number', 
                 names='category', 
                 color_discrete_sequence=px.colors.qualitative.Vivid,
                 category_orders={'category': ordem_categorias})
    
    fig.update_traces(textfont_size=16)

    fig.update_layout(
        title = 'Tickets by Category',
        title_font_size=20,  
        xaxis_title_font_size=16,
        yaxis_title_font_size=16,
    )

    return fig