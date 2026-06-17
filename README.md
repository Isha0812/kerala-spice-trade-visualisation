# Kerala's Ancient Spice Trade — Interactive Historical Visualisation

### A multi-chart interactive data visualisation exploring Kerala's maritime 
trade networks across the Roman, Arab, and Chinese eras

---

## Overview

This project visualises the historical spice trade routes connecting Kerala's 
major ports — Kozhikode, Kochi, and Kayamkulam — to trading partners across 
Rome, Arabia, and China between 30 BCE and 1500 CE.

Built as a university assignment focused on interactive data visualisation, 
the project uses Plotly to produce four distinct chart types, each telling a 
different dimension of the same story — how Kerala sat at the centre of the 
ancient world's most valuable trade network.

---

## The Story

Kerala's coastline was the origin point of the global spice trade. For over 
1,500 years, three monsoon-driven trade cycles connected Kerala to the Roman 
Empire, the Arab world, and imperial China:

- **Roman Era (30 BCE – 450 CE):** Kozhikode exported spices westward to 
  Alexandria and Rome via the NE monsoon
- **Arab Era (700 – 1300 CE):** Kochi became the dominant hub, trading with 
  Aden and Muscat along Arab maritime routes
- **Chinese Era (1400 – 1500 CE):** Kayamkulam connected Kerala to Guangzhou 
  and Malacca, exporting silk and textiles eastward

The monsoon winds were not a backdrop to this trade — they *were* the 
infrastructure. NE monsoon winds drove exports out; SW monsoon winds brought 
foreign traders in. Kerala merchants understood and exploited this cycle 
centuries before it was formally documented.

---

## Visualisations

### 1. Geographic Map — The Monsoon Clock
An interactive world map plotting all trade routes as weighted lines. Line 
thickness represents trade value. Red lines = NE monsoon export routes. Blue 
lines = SW monsoon import arrivals. Gold stars mark Kerala ports; grey circles 
mark foreign trading partners.

### 2. Sankey Diagram — Trade Flow Network
A three-layer flow diagram showing how trade moved from foreign ports into 
Kerala, and what commodities it produced. Left layer = foreign ports. Middle 
layer = Kerala ports (gold). Right layer = commodity categories. Hover over 
any flow for era, commodity, and historical context.

### 3. Treemap — The Spice & Silk Market
A hierarchical treemap breaking down trade value by era, port, and commodity 
category. Area size and colour intensity both represent trade value — allowing 
immediate visual comparison of which eras and commodities dominated.

### 4. Sunburst Chart — Historical Commodity Composition
A two-ring sunburst showing the commodity mix within each trading era. The 
inner ring represents eras (Roman, Arab, Chinese); the outer ring shows the 
commodity breakdown within each. Click any segment to isolate that era.

---

## Technical Stack

| Tool | Purpose |
|---|---|
| `plotly.graph_objects` | Geographic map, Sankey diagram |
| `plotly.express` | Treemap, Sunburst chart |
| `pandas` | Data manipulation and aggregation |
| HTML output | All charts exported as standalone interactive files |

---

## Project Structure
kerala-spice-trade-visualisation/

│

├── data/

│   └── trade_ports_kerala.csv

├── visuals/

│   ├── screenshot_map.png

│   ├── screenshot_sankey.png

│   ├── screenshot_treemap.png

│   └── screenshot_sunburst.png

├── kerala_monsoon_map_plotly.html

├── kerala_trade_flow_sankey.html

├── kerala_narrative_treemap.html

├── kerala_historical_sunburst.html

├── Trade_fixed.py

└── README.md
---

## How to Run

```bash
pip install plotly pandas
python Trade_fixed.py
```

This generates all four HTML files. Open any of them directly in a browser — 
no server required. All interactivity (hover, zoom, click) works locally.

---

## Key Findings

- **Kochi was the dominant Kerala port** across all eras, handling the highest 
  trade value ($250,000) driven by Arab spice demand
- **Spices dominated all three eras** — accounting for the majority of Kerala's 
  export value regardless of trading partner
- **The Arab era produced the highest total trade volume**, with Kochi–Aden and 
  Kochi–Muscat routes both active simultaneously
- **Department-level trade specialisation was clear** — Kozhikode served Roman 
  routes exclusively, while Kayamkulam was dedicated to Chinese trade

---

## Data Note

Trade values are normalised estimates based on historical scholarship on 
ancient Indian Ocean trade — not primary source records. The dataset was 
constructed for visualisation purposes and reflects relative magnitudes rather 
than exact figures.

---

## Author

**Isha Mohamed Rafi**
MSc Statistics with Data Science
Rajagiri College of Social Sciences, Kalamassery
[LinkedIn](your-linkedin-url) | [Email](mailto:ishamohamedrafi@gmail.com)