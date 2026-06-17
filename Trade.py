import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import io

# --- Data ---
csv_data = """Port,Port_ID,Region,Country,Latitude,Longitude,Era,Era_Start_Year,Era_End_Year,Main_Commodities,Commodity_Category,Trade_Volume,Trade_Value_USD,Direction,Connected_To,Connected_Port_ID,Historical_Note
Kozhikode,P01,Kerala,India,11.2588,75.7804,Roman,-30,450,Spices,Spices,8,100000,Export,Alexandria,P04,Important spice port for Roman trade
Kochi,P02,Kerala,India,9.9312,76.2673,Arab,700,1300,Spices and Textiles,Spices,9,250000,Export,Aden,P05,Key hub connecting Arab traders
Kayamkulam,P03,Kerala,India,9.18,76.53,Chinese,1400,1500,Silk,Textiles,6,150000,Export,Guangzhou,P06,Known for Chinese trade via maritime route
Alexandria,P04,Africa,Egypt,31.2001,29.9187,Roman,-30,450,Grain and Wine,Staple,7,120000,Import,Kozhikode,P01,Major Roman port
Rome,P07,Europe,Italy,41.9028,12.4964,Roman,-30,450,Artifacts,Luxury,5,80000,Import,Kozhikode,P01,Final destination for Roman trade
Aden,P05,Arabia,Yemen,12.7855,45.0187,Arab,700,1300,Incense and Spices,Spices,7,180000,Import,Kochi,P02,Strategic Arabian port
Guangzhou,P06,Asia,China,23.1291,113.2644,Chinese,1400,1500,Silk and Ceramics,Textiles,8,200000,Import,Kayamkulam,P03,Chinese trade hub
Colombo,P08,Sri Lanka,Sri Lanka,6.9271,79.8612,All,1000,1500,Cinnamon,Spices,5,90000,Import,Kochi,P02,Kochi-Colombo spice route
Muscat,P09,Arabia,Oman,23.588,58.3829,Arab,700,1300,Frankincense,Luxury,6,120000,Export,Kochi,P02,Intermediate Arab port
Malacca,P10,Asia,Malaysia,2.1896,102.2501,Chinese,1400,1500,Pearls and Tin,Metals,5,100000,Import,Kayamkulam,P03,Intermediate Chinese trade port
"""
df = pd.read_csv(io.StringIO(csv_data))

kerala_ports = ["Kozhikode", "Kochi", "Kayamkulam"]
era_colors = {'Roman': '#e41a1c', 'Arab': '#377eb8', 'Chinese': '#4daf4a', 'All': '#ff7f00'}
commodity_emojis = {'Spices': '🌶️', 'Textiles': '🧵', 'Staple': '🌾', 'Luxury': '💎', 'Metals': '🪙'}

df['Monsoon_Clock'] = df['Direction'].apply(
    lambda x: 'SW Monsoon Arrival (Import) 🔵' if x == 'Import' else 'NE Monsoon Departure (Export) 🔴'
)
df['Local_Control'] = df['Direction'].apply(
    lambda x: '👑 Kerala Supply Monopoly' if x == 'Export' else '💰 Foreign Demand/Payment'
)

ports_status_df = pd.DataFrame(kerala_ports, columns=['Port'])
def get_cosmo_status(port):
    if port == 'Kochi': return '⭐️ Major Cosmopolitan Hub'
    if port == 'Kozhikode': return '✨ Ancient Roman Hub'
    if port == 'Kayamkulam': return '🌊 Chinese Trading Outpost'
    return 'Trade Partner'
ports_status_df['Cosmopolitan_Status'] = ports_status_df['Port'].apply(get_cosmo_status)
df = df.merge(ports_status_df[['Port', 'Cosmopolitan_Status']], on='Port', how='left')
df = df.rename(columns={'Cosmopolitan_Status': 'Port_Status'}).fillna('Trade Partner')


# =================================================================
# 1. Geographic Map — Fixed to show full world scope so Rome/Alexandria visible
# =================================================================

# Build a proper coordinate lookup for all ports
coord_lookup = {}
for _, row in df.iterrows():
    coord_lookup[row['Port']] = (row['Latitude'], row['Longitude'])

# Add coordinates for connected ports that appear only as Connected_To
connected_coords = {
    'Alexandria': (31.2001, 29.9187),
    'Rome': (41.9028, 12.4964),
    'Aden': (12.7855, 45.0187),
    'Guangzhou': (23.1291, 113.2644),
    'Colombo': (6.9271, 79.8612),
    'Muscat': (23.588, 58.3829),
    'Malacca': (2.1896, 102.2501),
}
coord_lookup.update(connected_coords)

all_port_names = list(coord_lookup.keys())
all_lats = [coord_lookup[p][0] for p in all_port_names]
all_lons = [coord_lookup[p][1] for p in all_port_names]
is_kerala = [p in kerala_ports for p in all_port_names]

fig_map = go.Figure()

# Trade route lines
added_legend = {'Export': False, 'Import': False}
for _, row in df.iterrows():
    if row['Connected_To'] not in coord_lookup:
        continue
    line_color = '#FF4444' if row['Direction'] == 'Export' else '#4488FF'
    direction_label = 'NE Monsoon Departure (Export) 🔴' if row['Direction'] == 'Export' else 'SW Monsoon Arrival (Import) 🔵'
    show_leg = not added_legend[row['Direction']]
    if show_leg:
        added_legend[row['Direction']] = True

    fig_map.add_trace(go.Scattergeo(
        lat=[row['Latitude'], coord_lookup[row['Connected_To']][0]],
        lon=[row['Longitude'], coord_lookup[row['Connected_To']][1]],
        mode='lines',
        line=dict(width=max(1.5, row['Trade_Value_USD'] / 60000), color=line_color),
        showlegend=show_leg,
        name=direction_label,
        hovertemplate=(
            f'<b>Route:</b> {row["Port"]} → {row["Connected_To"]}<br>'
            f'<b>Era:</b> {row["Era"]}<br>'
            f'<b>Monsoon:</b> {row["Monsoon_Clock"]}<br>'
            f'<b>Commodity:</b> {row["Main_Commodities"]}<br>'
            f'<b>Value:</b> ${row["Trade_Value_USD"]:,}<extra></extra>'
        )
    ))

# Port markers
fig_map.add_trace(go.Scattergeo(
    lat=all_lats,
    lon=all_lons,
    mode='markers+text',
    marker=dict(
        size=[16 if k else 10 for k in is_kerala],
        symbol=['star' if k else 'circle' for k in is_kerala],
        color=['#FFD700' if k else '#CCCCCC' for k in is_kerala],
        line=dict(width=2, color='black')
    ),
    text=all_port_names,
    textposition='top center',
    textfont=dict(size=9, color='white'),
    hovertemplate='<b>%{text}</b><extra></extra>',
    showlegend=False
))

fig_map.update_layout(
    title=dict(text='1. Geographic Map: The Monsoon Clock 🧭<br><sup>Gold stars = Kerala ports | Line thickness = trade value</sup>',
               font=dict(size=16, color='white')),
    font=dict(color='white'),
    paper_bgcolor='#1a1a2e',
    legend=dict(bgcolor='rgba(0,0,0,0.5)', font=dict(color='white'), x=0.01, y=0.99),
    geo=dict(
        projection_type='natural earth',
        showland=True,
        landcolor='#2d4a22',
        oceancolor='#0a1628',
        countrycolor='#555555',
        coastlinecolor='#888888',
        showcoastlines=True,
        showcountries=True,
        lataxis_range=[-15, 55],
        lonaxis_range=[-10, 135],
    ),
    height=650
)
fig_map.write_html("kerala_monsoon_map_plotly.html")
print("✓ Map fixed")


# =================================================================
# 2. Sankey Diagram — Completely restructured: World → Kerala → Commodity
# =================================================================
# The story: foreign trading partners → Kerala ports → commodities traded
# This gives a clear LEFT to RIGHT flow that Plotly renders correctly

# Build three layers of nodes
foreign_ports = [p for p in df['Connected_To'].unique() if p not in kerala_ports]

# Layer 1: Foreign ports (sources)
# Layer 2: Kerala ports (middle)  
# Layer 3: Commodity categories (targets)

commodities = df[df['Port'].isin(kerala_ports)]['Commodity_Category'].unique().tolist()

all_nodes = foreign_ports + kerala_ports + commodities
node_idx = {name: i for i, name in enumerate(all_nodes)}

# Node colors
node_colors = (
    ['#808080'] * len(foreign_ports) +          # foreign ports: gray
    ['#FFD700', '#FFD700', '#FFD700'] +          # kerala ports: gold
    ['#ff6347', '#4682b4', '#9acd32', '#ffd700', '#a9a9a9'][:len(commodities)]  # commodities
)

# Build links
sources, targets, values, colors, customdata = [], [], [], [], []

# Links: Foreign port → Kerala port
for _, row in df.iterrows():
    foreign = row['Connected_To'] if row['Port'] in kerala_ports else row['Port']
    kerala = row['Port'] if row['Port'] in kerala_ports else row['Connected_To']
    
    if foreign in node_idx and kerala in node_idx:
        era = row['Era']
        color_map = {'Roman': 'rgba(228,26,28,0.4)', 'Arab': 'rgba(55,126,184,0.4)',
                     'Chinese': 'rgba(77,175,74,0.4)', 'All': 'rgba(255,127,0,0.4)'}
        sources.append(node_idx[foreign])
        targets.append(node_idx[kerala])
        values.append(row['Trade_Value_USD'])
        colors.append(color_map.get(era, 'rgba(150,150,150,0.4)'))
        customdata.append([era, row['Main_Commodities'], row['Historical_Note']])

# Links: Kerala port → Commodity
kerala_commodity = df[df['Port'].isin(kerala_ports)].groupby(['Port', 'Commodity_Category'])['Trade_Value_USD'].sum().reset_index()
for _, row in kerala_commodity.iterrows():
    if row['Port'] in node_idx and row['Commodity_Category'] in node_idx:
        sources.append(node_idx[row['Port']])
        targets.append(node_idx[row['Commodity_Category']])
        values.append(row['Trade_Value_USD'])
        colors.append('rgba(255,215,0,0.35)')
        customdata.append(['Kerala Export', row['Commodity_Category'], ''])

fig_sankey = go.Figure(data=[go.Sankey(
    arrangement='snap',
    node=dict(
        pad=25,
        thickness=25,
        line=dict(color='black', width=0.8),
        label=all_nodes,
        color=node_colors,
        hovertemplate='<b>%{label}</b><br>Total flow: $%{value:,.0f}<extra></extra>'
    ),
    link=dict(
        source=sources,
        target=targets,
        value=values,
        color=colors,
        hovertemplate=(
            '<b>%{source.label} → %{target.label}</b><br>'
            'Era: %{customdata[0]}<br>'
            'Commodities: %{customdata[1]}<br>'
            'Note: %{customdata[2]}<br>'
            'Value: $%{value:,.0f}<extra></extra>'
        ),
        customdata=customdata
    )
)])

fig_sankey.update_layout(
    title=dict(
        text='2. Sankey Diagram: Trade Flow Network & Monopoly 👑<br>'
             '<sup>Gray = Foreign ports | Gold = Kerala ports | Right = Commodities | Color = Era</sup>',
        font=dict(size=16)
    ),
    font=dict(size=11),
    height=600,
    paper_bgcolor='#fafafa'
)
fig_sankey.write_html("kerala_trade_flow_sankey.html")
print("✓ Sankey fixed")


# =================================================================
# 3. Treemap — unchanged, already works well
# =================================================================

df_treemap = df.copy()
df_treemap['Commodity_Visual'] = df_treemap.apply(
    lambda row: f"{commodity_emojis.get(row['Commodity_Category'], '📦')} {row['Commodity_Category']}", axis=1
)
df_treemap['Port_Visual'] = df_treemap.apply(
    lambda row: f"⚓ {row['Port']} ({row['Direction']})", axis=1
)

fig_treemap = px.treemap(
    df_treemap,
    path=[px.Constant("Kerala Trade Analysis"), 'Era', 'Port_Visual', 'Commodity_Visual'],
    values='Trade_Value_USD',
    color='Trade_Value_USD',
    color_continuous_scale='Sunsetdark',
)
fig_treemap.update_traces(
    textinfo="label+value",
    hovertemplate=(
        '<b>%{label}</b><br>'
        'Value: %{value:,.0f}<br>'
        'Commodities: %{customdata[0]}<br>'
        'Port Status: %{customdata[1]}<extra></extra>'
    ),
    customdata=df_treemap[['Main_Commodities', 'Port_Status']].values
)
fig_treemap.update_layout(
    title_font_size=20,
    title_text='3. Treemap: The Spice & Silk Market 🌶️💰'
)
fig_treemap.write_html("kerala_narrative_treemap.html")
print("✓ Treemap unchanged")


# =================================================================
# 4. Sunburst — unchanged, already works well
# =================================================================

df_sunburst = df.groupby(['Era', 'Commodity_Category'], observed=True).agg(
    Trade_Value_USD=('Trade_Value_USD', 'sum'),
    Main_Commodities=('Main_Commodities', lambda x: ', '.join(x.unique()))
).reset_index()

full_color_map = {**era_colors,
                  'Spices': '#ff6347', 'Staple': '#9acd32', 'Luxury': '#ffd700',
                  'Textiles': '#4682b4', 'Metals': '#a9a9a9'}

fig_sunburst = px.sunburst(
    df_sunburst,
    path=['Era', 'Commodity_Category'],
    values='Trade_Value_USD',
    color='Era',
    color_discrete_map=full_color_map,
    title='4. Sunburst Chart: Historical Commodity Composition 📈'
)
fig_sunburst.update_traces(
    hovertemplate=(
        '<b>%{label}</b><br>'
        'Value: %{value:,.0f} units<br>'
        'Commodities: %{customdata[0]}<extra></extra>'
    ),
    customdata=df_sunburst[['Main_Commodities']].values
)
fig_sunburst.write_html("kerala_historical_sunburst.html")
print("✓ Sunburst unchanged")

print("\n--- All 4 visualisations generated ---")
print("1. kerala_monsoon_map_plotly.html   — world scope, Rome/Alexandria now visible")
print("2. kerala_trade_flow_sankey.html    — fixed: Foreign → Kerala → Commodity flow")
print("3. kerala_narrative_treemap.html    — unchanged")
print("4. kerala_historical_sunburst.html  — unchanged")