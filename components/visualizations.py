"""
Visualization Components
Reusable charts and visual elements for the UI
"""

import plotly.graph_objects as go
import plotly.express as px
from config import CHART_COLORS, COLORS


def create_risk_gauge(score, title="Risk Score"):
    """Create a gauge chart for risk visualization"""
    
    # Determine color based on score
    if score >= 80:
        color = CHART_COLORS['fraud_high']
    elif score >= 60:
        color = CHART_COLORS['fraud_medium']
    else:
        color = CHART_COLORS['fraud_low']
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': title, 'font': {'size': 24}},
        number={'font': {'size': 40}},
        gauge={
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkgray"},
            'bar': {'color': color},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 30], 'color': '#d1fae5'},
                {'range': [30, 60], 'color': '#fef3c7'},
                {'range': [60, 80], 'color': '#fed7aa'},
                {'range': [80, 100], 'color': '#fecaca'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 80
            }
        }
    ))
    
    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=60, b=20),
        paper_bgcolor='rgba(0,0,0,0)',
        font={'color': '#1f2937', 'family': 'Inter, sans-serif'}
    )
    
    return fig


def create_bias_breakdown(bias_findings):
    """Create a bar chart showing bias by category"""
    
    categories = []
    counts = []
    colors = []
    
    for category, data in bias_findings.items():
        if data['detected']:
            categories.append(category.replace('_', ' ').title())
            counts.append(data['count'])
            
            # Color by severity
            if data['severity'] == 'high':
                colors.append(CHART_COLORS['fraud_high'])
            elif data['severity'] == 'medium':
                colors.append(CHART_COLORS['fraud_medium'])
            else:
                colors.append(CHART_COLORS['fraud_low'])
    
    if not categories:
        # No bias detected
        fig = go.Figure()
        fig.add_annotation(
            text="No bias detected ✅",
            xref="paper", yref="paper",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(size=20, color='#10b981')
        )
    else:
        fig = go.Figure(data=[
            go.Bar(
                x=categories,
                y=counts,
                marker_color=colors,
                text=counts,
                textposition='auto',
            )
        ])
        
        fig.update_layout(
            title="Bias Instances by Category",
            xaxis_title="Bias Category",
            yaxis_title="Number of Instances",
            showlegend=False
        )
    
    fig.update_layout(
        height=350,
        margin=dict(l=20, r=20, t=60, b=20),
        paper_bgcolor='rgba(0,0,0,0)',
        font={'color': '#1f2937', 'family': 'Inter, sans-serif'}
    )
    
    return fig


def create_skill_match_radar(category_matches):
    """Create a radar chart for skill matching by category"""
    
    categories = []
    percentages = []
    
    for category, data in category_matches.items():
        if data['required'] > 0:  # Only show categories with requirements
            categories.append(category.replace('_', ' ').title())
            percentages.append(data['percentage'])
    
    if not categories:
        # No skills to compare
        fig = go.Figure()
        fig.add_annotation(
            text="No skills to compare",
            xref="paper", yref="paper",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(size=16, color='#6b7280')
        )
    else:
        fig = go.Figure(data=go.Scatterpolar(
            r=percentages,
            theta=categories,
            fill='toself',
            fillcolor='rgba(99, 102, 241, 0.3)',
            line=dict(color=COLORS['primary'], width=2)
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )
            ),
            showlegend=False,
            title="Skill Match by Category"
        )
    
    fig.update_layout(
        height=400,
        margin=dict(l=40, r=40, t=60, b=40),
        paper_bgcolor='rgba(0,0,0,0)',
        font={'color': '#1f2937', 'family': 'Inter, sans-serif'}
    )
    
    return fig


def create_quality_breakdown(scores_dict):
    """Create a horizontal bar chart for quality metrics"""
    
    metrics = list(scores_dict.keys())
    values = list(scores_dict.values())
    
    # Color bars based on value
    colors = []
    for val in values:
        if val >= 80:
            colors.append(CHART_COLORS['fraud_low'])
        elif val >= 60:
            colors.append(CHART_COLORS['fraud_medium'])
        else:
            colors.append(CHART_COLORS['fraud_high'])
    
    fig = go.Figure(data=[
        go.Bar(
            y=metrics,
            x=values,
            orientation='h',
            marker_color=colors,
            text=[f"{v:.0f}%" for v in values],
            textposition='auto',
        )
    ])
    
    fig.update_layout(
        title="Quality Metrics Breakdown",
        xaxis_title="Score (%)",
        yaxis_title="",
        showlegend=False,
        height=300,
        margin=dict(l=20, r=20, t=60, b=20),
        paper_bgcolor='rgba(0,0,0,0)',
        font={'color': '#1f2937', 'family': 'Inter, sans-serif'}
    )
    
    fig.update_xaxes(range=[0, 100])
    
    return fig


def create_skill_distribution(skills_by_category):
    """Create a pie chart showing skill distribution"""
    
    categories = []
    counts = []
    
    for category, skills in skills_by_category.items():
        if skills:
            categories.append(category.replace('_', ' ').title())
            counts.append(len(skills))
    
    if not categories:
        fig = go.Figure()
        fig.add_annotation(
            text="No skills detected",
            xref="paper", yref="paper",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(size=16, color='#6b7280')
        )
    else:
        fig = go.Figure(data=[go.Pie(
            labels=categories,
            values=counts,
            hole=.4,
            marker_colors=CHART_COLORS['bias_categories']
        )])
        
        fig.update_layout(
            title="Skills by Category",
            showlegend=True
        )
    
    fig.update_layout(
        height=350,
        margin=dict(l=20, r=20, t=60, b=20),
        paper_bgcolor='rgba(0,0,0,0)',
        font={'color': '#1f2937', 'family': 'Inter, sans-serif'}
    )
    
    return fig
