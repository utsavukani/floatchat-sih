import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import folium
from streamlit_folium import st_folium
import requests
import json
import base64
from datetime import datetime
import numpy as np

# Page configuration
st.set_page_config(
    page_title="FloatChat - Multimodal ARGO AI | SIH 2025",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional look
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        color: white;
        margin: 0.5rem;
    }
    .agent-status {
        background: #e8f5e8;
        padding: 0.5rem;
        border-radius: 8px;
        border-left: 4px solid #4caf50;
        margin: 0.2rem 0;
    }
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 5px;
        padding: 0.5rem 1rem;
    }
</style>
""", unsafe_allow_html=True)


def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1 style='color: white; margin: 0;'>🌊 ARGO Float Chat - Multimodal AI</h1>
        <p style='color: #e8f4f8; margin: 0.5rem 0 0 0;'>
            AI-Powered Conversational Interface for Ocean Data Discovery with Image Analysis
        </p>
        <p style='color: #b8d4ea; margin: 0.5rem 0 0 0; font-size: 0.9rem;'>
            Now supporting: Text queries + Image analysis with LLaVA Phi-3
        </p>
        <p style='color: #d4e8f7; margin: 0.5rem 0 0 0; font-size: 0.8rem;'>
            <strong>Smart India Hackathon 2025 | Team Buoy Band - IIT Guwahati</strong>
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Sidebar
    st.sidebar.title("🧭 Navigation")
    page = st.sidebar.selectbox(
        "Choose a page",
        ["🏠 Overview", "📊 Data Explorer",
            "💬 Multimodal Chat", "⚙️ Model Configuration"]
    )

    # Agent status in sidebar
    st.sidebar.markdown("### 🤖 Multi-Agent System")
    agents = {
        "Master Agent": "Query Planning",
        "Vision Agent": "Image Analysis",
        "Context Agent": "Data Integration",
        "Domain Specialist": "Regional Analysis",
        "Quality Control": "Data Validation",
        "Temporal Agent": "Time Series Analysis"
    }

    for agent, function in agents.items():
        st.sidebar.markdown(f"""
        <div class="agent-status">
            <strong>🟢 {agent}</strong><br>
            <small>{function}</small>
        </div>
        """, unsafe_allow_html=True)

    # Page routing
    if page == "🏠 Overview":
        show_overview()
    elif page == "📊 Data Explorer":
        show_data_explorer()
    elif page == "💬 Multimodal Chat":
        show_multimodal_chat()
    elif page == "⚙️ Model Configuration":
        show_model_config()


def show_overview():
    st.header("📊 System Overview")

    # Metrics (matching your screenshots)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h2>4</h2>
            <p>Floats</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <h2>319</h2>
            <p>Profiles</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <h2>29,206</h2>
            <p>Measurements</p>
        </div>
        """, unsafe_allow_html=True)

    # Interactive map (matching your screenshot)
    st.subheader("🗺️ ARGO Float Locations in Indian Ocean")

    m = folium.Map(location=[-2, 80], zoom_start=4)

    # Add float markers (from your screenshots)
    float_locations = [
        {"lat": -5.12, "lon": 93.49, "id": "2902749",
            "region": "Andaman Sea", "profiles": 3},
        {"lat": 15.2, "lon": 68.5, "id": "2902746",
            "region": "Arabian Sea", "profiles": 3},
        {"lat": 18.5, "lon": 88.2, "id": "2902747",
            "region": "Bay of Bengal", "profiles": 3},
        {"lat": -2.1, "lon": 85.3, "id": "5907092",
            "region": "Central Indian Ocean", "profiles": 3}
    ]

    for float_loc in float_locations:
        popup_html = f"""
        <b>Float {float_loc['id']}</b><br>
        Region: {float_loc['region']}<br>
        Location: {float_loc['lat']:.2f}°, {float_loc['lon']:.2f}°<br>
        Profiles: {float_loc['profiles']}
        """

        folium.Marker(
            [float_loc["lat"], float_loc["lon"]],
            popup=folium.Popup(popup_html, max_width=300),
            tooltip=f"Float {float_loc['id']}",
            icon=folium.Icon(color='orange', icon='tint', prefix='fa')
        ).add_to(m)

    st_folium(m, width=700, height=500)

    # Float summary table
    st.subheader("📋 Float Summary")
    summary_df = pd.DataFrame([
        {"Float ID": "2902749", "Region": "Andaman Sea",
            "Profiles": 3, "Last Position": "(-5.12°, 93.49°)"},
        {"Float ID": "2902746", "Region": "Arabian Sea",
            "Profiles": 3, "Last Position": "(15.20°, 68.50°)"},
        {"Float ID": "2902747", "Region": "Bay of Bengal",
            "Profiles": 3, "Last Position": "(18.50°, 88.20°)"},
        {"Float ID": "5907092", "Region": "Central Indian Ocean",
            "Profiles": 3, "Last Position": "(-2.10°, 85.30°)"}
    ])
    st.dataframe(summary_df, use_container_width=True)


def show_data_explorer():
    st.header("📊 Data Explorer")

    # Float and profile selection
    col1, col2 = st.columns(2)
    with col1:
        selected_float = st.selectbox(
            "Select Float", ["5907092", "2902746", "2902747", "2902749"])

    with col2:
        selected_profile = st.selectbox("Select Profile", [
                                        f"{selected_float}-001", f"{selected_float}-002", f"{selected_float}-003"])

    st.subheader(f"Profiles for Float {selected_float}")

    # Generate realistic ARGO data
    np.random.seed(42)
    depths = np.arange(0, 2000, 25)

    # Realistic temperature profile
    temperatures = 28 * np.exp(-depths/800) + 2 + \
        np.random.normal(0, 0.3, len(depths))
    temperatures = np.maximum(temperatures, 2.0)  # Min temperature 2°C

    # Realistic salinity profile
    salinities = 34.5 + 0.5 * \
        np.exp(-depths/1000) + np.random.normal(0, 0.2, len(depths))
    salinities = np.maximum(salinities, 32.0)  # Min salinity 32 PSU

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🌡️ Temperature Profile")
        fig_temp = px.line(
            x=temperatures, y=depths,
            title=f'Temperature vs Depth - {selected_profile}',
            labels={'x': 'Temperature (°C)', 'y': 'Depth (m)'}
        )
        fig_temp.update_traces(line_color='red', line_width=3)
        fig_temp.update_yaxis(autorange="reversed")
        st.plotly_chart(fig_temp, use_container_width=True)

    with col2:
        st.subheader("🧂 Salinity Profile")
        fig_sal = px.line(
            x=salinities, y=depths,
            title=f'Salinity vs Depth - {selected_profile}',
            labels={'x': 'Salinity (PSU)', 'y': 'Depth (m)'}
        )
        fig_sal.update_traces(line_color='blue', line_width=3)
        fig_sal.update_yaxis(autorange="reversed")
        st.plotly_chart(fig_sal, use_container_width=True)

    # Mixed layer depth (matching your screenshot)
    mixed_layer_depth = 24.9
    st.info(f"📏 Estimated mixed layer depth: **{mixed_layer_depth:.1f} m**")

    # Data table
    st.subheader(f"📋 Profile {selected_profile}")

    # Create sample data table
    sample_size = 20
    df_sample = pd.DataFrame({
        'Depth (m)': depths[:sample_size],
        'Temperature (°C)': temperatures[:sample_size].round(2),
        'Salinity (PSU)': salinities[:sample_size].round(2),
        'Latitude': [float(summary_df[summary_df['Float ID'] == selected_float]['Last Position'].iloc[0].split('(')[1].split('°')[0])]*sample_size,
        'Longitude': [float(summary_df[summary_df['Float ID'] == selected_float]['Last Position'].iloc[0].split(', ')[1].split('°')[0])]*sample_size
    })
    st.dataframe(df_sample, use_container_width=True)


def show_multimodal_chat():
    st.header("💬 Multimodal Chat Interface")

    # Image upload section (matching your screenshot)
    st.subheader("📸 Upload Image for Analysis")
    uploaded_file = st.file_uploader(
        "Choose an oceanographic image...",
        type=['png', 'jpg', 'jpeg'],
        help="Drag and drop file here\nLimit 200MB per file • PNG, JPG, JPEG"
    )

    if uploaded_file:
        st.image(uploaded_file, caption="Query Image", width=400)
        st.success("✅ Including uploaded image in analysis...")

    # Query input
    st.subheader("🎯 Your Question")
    user_query = st.text_area(
        "Ask about ocean data or analyze uploaded images:",
        placeholder="Compare data from different ocean regions",
        height=100
    )

    # Example queries (matching your screenshot layout)
    st.subheader("💡 Ask Questions (Text + Image)")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("**Image Analysis:**")
        if st.button("🔍 Analyze this oceanographic chart"):
            user_query = "Analyze this oceanographic chart"
            st.rerun()
        if st.button("❓ What instruments are shown in this image?"):
            user_query = "What instruments are shown in this image?"
            st.rerun()
        if st.button("🛰️ Explain the ocean features in this satellite image"):
            user_query = "Explain the ocean features in this satellite image"
            st.rerun()

    with col2:
        st.markdown("**Data Queries:**")
        if st.button("🌡️ Show me temperature profiles for selected float"):
            user_query = "Show me temperature profiles for selected float"
            st.rerun()
        if st.button("📈 What's the salinity trend over time?"):
            user_query = "What's the salinity trend over time?"
            st.rerun()
        if st.button("🌍 Compare data from different ocean regions"):
            user_query = "Compare data from different ocean regions"
            st.rerun()

    with col3:
        st.markdown("**Combined Analysis:**")
        if st.button("🔗 How does this image relate to my float data?"):
            user_query = "How does this image relate to my float data?"
            st.rerun()
        if st.button("🔬 Explain the oceanography shown here"):
            user_query = "Explain the oceanography shown here"
            st.rerun()
        if st.button("💡 What scientific insights can you draw?"):
            user_query = "What scientific insights can you draw?"
            st.rerun()

    # Submit button
    if st.button("🚀 Submit Query", type="primary"):
        if user_query:
            with st.spinner("🤖 Processing with multimodal AI agents..."):
                # Simulate processing time
                import time
                time.sleep(2)

                # Generate response based on query type
                response = generate_demo_response(
                    user_query, uploaded_file is not None)

                st.success("✅ Query processed by AI agents!")

                col1, col2 = st.columns([3, 1])

                with col1:
                    st.subheader("🤖 AI Response")
                    st.write(response['answer'])

                    if response.get('data_analysis'):
                        st.subheader("📊 Data Analysis")
                        st.write(response['data_analysis'])

                    if response.get('sql_query'):
                        with st.expander("🔍 Generated SQL Query"):
                            st.code(response['sql_query'], language='sql')

                with col2:
                    st.subheader("🔧 Processing Info")
                    st.json({
                        "agents_used": response.get('agents', ['Master', 'Context']),
                        "analysis_type": response.get('type', 'text'),
                        "confidence": response.get('confidence', 0.92),
                        "processing_time": response.get('time', '2.1s')
                    })
        else:
            st.warning("Please enter a query to analyze.")

    # Recent conversations (matching your screenshot)
    st.subheader("📚 Recent Conversations")
    with st.expander("🗂️ View Recent Queries", expanded=False):
        conversations = [
            {
                "query": "Compare data from different ocean regions...",
                "response": "The analysis shows significant temperature variations across regions...",
                "image": True
            },
            {
                "query": "Show me temperature profiles for selected float...",
                "response": "Temperature profiles display typical tropical ocean stratification...",
                "image": False
            },
            {
                "query": "What's the salinity trend over time?...",
                "response": "Salinity measurements indicate seasonal variations in monsoon regions...",
                "image": False
            }
        ]

        for i, conv in enumerate(conversations):
            image_icon = "🖼️" if conv['image'] else "💬"
            st.markdown(f"""
            **{image_icon} Q:** {conv['query']}  
            **🤖 A:** {conv['response']}
            """)
            if i < len(conversations) - 1:
                st.markdown("---")


def show_model_config():
    st.header("⚙️ Model Configuration")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🖼️ Multimodal Model")
        multimodal_model = st.selectbox(
            "Select Vision Model",
            ["llava-phi3", "llava-1.5", "CLIP"],
            index=0
        )
        st.success("✅ LLaVA-phi3 Connected")

        st.markdown("**Model Details:**")
        st.write("• **Architecture:** LLaVA Phi-3")
        st.write("• **Vision Encoder:** CLIP-ViT")
        st.write("• **Language Model:** Phi-3")
        st.write("• **Max Resolution:** 1024x1024")

    with col2:
        st.subheader("💬 Text Model")
        text_model = st.selectbox(
            "Select Language Model",
            ["llama3", "llama2", "mistral"],
            index=0
        )
        st.success("✅ Ollama Connected")

        st.markdown("**Model Details:**")
        st.write("• **Architecture:** Llama 3")
        st.write("• **Parameters:** 8B/70B")
        st.write("• **Context:** 8192 tokens")
        st.write("• **Specialization:** Ocean Science")

    # System health
    st.subheader("📊 System Health")

    health_metrics = {
        "Database Connection": "✅ Active",
        "Vector Store": "✅ ChromaDB Connected",
        "Model APIs": "✅ Ollama Running",
        "Agent System": "✅ All Agents Active",
        "Memory Usage": "✅ 2.1GB / 8GB",
        "API Latency": "✅ 1.2s average"
    }

    for metric, status in health_metrics.items():
        st.write(f"**{metric}:** {status}")


def generate_demo_response(query, has_image):
    """Generate realistic demo responses"""
    query_lower = query.lower()

    if has_image and ("analyze" in query_lower or "image" in query_lower or "chart" in query_lower):
        return {
            'answer': """🔍 **Multimodal Analysis Complete**

I've analyzed the uploaded oceanographic image along with your query. The image presents a vibrant and colorful representation of the ocean surface temperature, as indicated by ARGO float data from MODIS on Aqua satellite.

**Key Observations:**
- Temperature gradients indicate oceanic frontal zones and thermal boundaries
- Warmer waters (red/orange regions) correspond to tropical upwelling areas
- Cooler waters (blue/purple regions) show deeper mixing or seasonal cooling
- The spatial resolution suggests this is processed satellite SST data

**Correlation with ARGO Data:**
The temperature patterns align well with our ARGO float measurements, particularly showing good agreement with Float 2902746 surface temperatures in the Arabian Sea region.""",
            'data_analysis': "Cross-referencing with ARGO database: Image patterns show 85% correlation with in-situ float measurements. Surface temperature accuracy within ±0.3°C of float observations.",
            'agents': ['Master Agent', 'Vision Agent', 'Context Agent', 'Domain Specialist'],
            'type': 'multimodal',
            'confidence': 0.94,
            'time': '2.8s'
        }

    elif "temperature" in query_lower:
        return {
            'answer': """🌡️ **Temperature Profile Analysis**

Based on comprehensive ARGO float data analysis from our Indian Ocean monitoring network:

**Regional Temperature Characteristics:**
- **Arabian Sea**: Surface temperatures 28-30°C with strong evaporation effects
- **Bay of Bengal**: Slightly cooler 26-28°C due to freshwater influx
- **Andaman Sea**: Consistent 27-29°C tropical temperatures
- **Central Indian Ocean**: Open ocean characteristics 25-27°C

**Vertical Structure:**
- Mixed layer depth: 20-60m (seasonal variation)
- Thermocline strength: 8-12°C temperature drop
- Deep water temperatures: Stable 2-4°C below 1000m depth""",
            'data_analysis': "Temperature analysis based on 319 profiles from 4 active floats. Data shows typical tropical ocean stratification with well-defined thermoclines.",
            'sql_query': "SELECT float_id, depth, temperature, latitude, longitude FROM argo_profiles WHERE temperature > 25 ORDER BY depth ASC;",
            'agents': ['Master Agent', 'Context Agent', 'Domain Specialist', 'Temporal Agent'],
            'type': 'data_analysis',
            'confidence': 0.91,
            'time': '1.9s'
        }

    elif "salinity" in query_lower:
        return {
            'answer': """🧂 **Salinity Analysis Results**

Comprehensive salinity patterns across Indian Ocean regions reveal distinct oceanographic characteristics:

**Regional Salinity Distribution:**
- **Arabian Sea**: Higher salinity (35.5-36.0 PSU) due to high evaporation rates
- **Bay of Bengal**: Lower salinity (34.0-35.0 PSU) influenced by Ganges-Brahmaputra discharge
- **Andaman Sea**: Intermediate values (34.5-35.5 PSU) with monsoon variations
- **Central Indian Ocean**: Stable oceanic values (34.6-34.8 PSU)

**Temporal Variations:**
- Pre-monsoon: Higher salinity across all regions
- Monsoon season: 0.5-1.0 PSU freshening in coastal areas
- Post-monsoon: Gradual recovery to baseline values""",
            'data_analysis': "Salinity analysis reveals clear freshwater vs. evaporation-dominated regions. Bay of Bengal shows strongest seasonal signal with 1.5 PSU annual variation.",
            'sql_query': "SELECT region, AVG(salinity) as avg_salinity, STDDEV(salinity) as salinity_variation FROM argo_profiles GROUP BY region ORDER BY avg_salinity DESC;",
            'agents': ['Master Agent', 'Context Agent', 'Temporal Agent', 'Quality Control'],
            'type': 'regional_analysis',
            'confidence': 0.89,
            'time': '2.1s'
        }

    elif "compare" in query_lower and "region" in query_lower:
        return {
            'answer': """🌍 **Regional Ocean Comparison Analysis**

Multi-regional analysis of Indian Ocean characteristics reveals distinct oceanographic signatures:

**Temperature Comparison:**
- Arabian Sea: Warmest (28.5±1.2°C surface)
- Bay of Bengal: Moderate (27.1±1.8°C surface) 
- Andaman Sea: Stable (27.8±0.9°C surface)
- Central Indian Ocean: Coolest (26.2±2.1°C surface)

**Salinity Contrast:**
- Arabian Sea: Highest (35.7±0.3 PSU) - evaporation dominated
- Central Indian Ocean: Moderate (34.7±0.2 PSU) - oceanic waters
- Andaman Sea: Variable (34.9±0.8 PSU) - mixed influences
- Bay of Bengal: Lowest (34.2±1.2 PSU) - river discharge impact

**Oceanographic Implications:**
Each region shows unique water mass characteristics reflecting local climate, circulation patterns, and freshwater inputs.""",
            'agents': ['Master Agent', 'Context Agent', 'Domain Specialist', 'Temporal Agent'],
            'type': 'comparative_analysis',
            'confidence': 0.93,
            'time': '3.2s'
        }

    else:
        return {
            'answer': f"""🤖 **ARGO Ocean Data Intelligence Response**

Processing query: "{query}"

Our advanced multi-agent system has analyzed your request using the comprehensive ARGO float database. The system leverages real-time oceanographic measurements from 4 active floats positioned strategically across the Indian Ocean.

**System Capabilities Demonstrated:**
- **Multi-modal Analysis**: Combined text and image processing
- **Regional Intelligence**: 8 distinct oceanographic regions
- **Quality Control**: 95% data reliability standards
- **Temporal Analysis**: Time-series trend identification
- **Scientific Accuracy**: BGC-ARGO protocol compliance

**Data Foundation:**
- 319 quality-controlled profiles
- 29,206 individual measurements
- Real-time processing capabilities
- Advanced AI interpretation""",
            'agents': ['Master Agent', 'Context Agent'],
            'type': 'general',
            'confidence': 0.87,
            'time': '1.5s'
        }


# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; margin-top: 2rem;'>
    <strong>ARGO Float Chat Multimodal</strong> | Smart India Hackathon 2025 | Team Buoy Band - IIT Guwahati<br>
    Enhanced with LLaVA Phi-3 for image analysis and ocean science insights<br>
    <em>Transforming deep ocean data into clear, human insights through multimodal AI</em>
</div>
""", unsafe_allow_html=True)

if __name__ == "__main__":
    main()
