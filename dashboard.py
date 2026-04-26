{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": []
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "code",
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "a2d8443e",
        "outputId": "2a43c01e-d081-4fea-9ae2-2229cc1f1a18"
      },
      "source": [
        "!pip install streamlit streamlit_folium transformers torch pandas requests folium"
      ],
      "execution_count": 5,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Requirement already satisfied: streamlit in /usr/local/lib/python3.12/dist-packages (1.56.0)\n",
            "Requirement already satisfied: streamlit_folium in /usr/local/lib/python3.12/dist-packages (0.27.1)\n",
            "Requirement already satisfied: transformers in /usr/local/lib/python3.12/dist-packages (5.0.0)\n",
            "Requirement already satisfied: torch in /usr/local/lib/python3.12/dist-packages (2.10.0+cpu)\n",
            "Requirement already satisfied: pandas in /usr/local/lib/python3.12/dist-packages (2.2.2)\n",
            "Requirement already satisfied: requests in /usr/local/lib/python3.12/dist-packages (2.32.4)\n",
            "Requirement already satisfied: folium in /usr/local/lib/python3.12/dist-packages (0.20.0)\n",
            "Requirement already satisfied: altair!=5.4.0,!=5.4.1,<7,>=4.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (5.5.0)\n",
            "Requirement already satisfied: blinker<2,>=1.5.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (1.9.0)\n",
            "Requirement already satisfied: cachetools<8,>=5.5 in /usr/local/lib/python3.12/dist-packages (from streamlit) (6.2.6)\n",
            "Requirement already satisfied: click<9,>=7.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (8.3.2)\n",
            "Requirement already satisfied: gitpython!=3.1.19,<4,>=3.0.7 in /usr/local/lib/python3.12/dist-packages (from streamlit) (3.1.46)\n",
            "Requirement already satisfied: numpy<3,>=1.23 in /usr/local/lib/python3.12/dist-packages (from streamlit) (2.0.2)\n",
            "Requirement already satisfied: packaging>=20 in /usr/local/lib/python3.12/dist-packages (from streamlit) (26.0)\n",
            "Requirement already satisfied: pillow<13,>=7.1.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (11.3.0)\n",
            "Requirement already satisfied: pydeck<1,>=0.8.0b4 in /usr/local/lib/python3.12/dist-packages (from streamlit) (0.9.2)\n",
            "Requirement already satisfied: protobuf<8,>=3.20 in /usr/local/lib/python3.12/dist-packages (from streamlit) (5.29.6)\n",
            "Requirement already satisfied: pyarrow>=7.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (18.1.0)\n",
            "Requirement already satisfied: tenacity<10,>=8.1.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (9.1.4)\n",
            "Requirement already satisfied: toml<2,>=0.10.1 in /usr/local/lib/python3.12/dist-packages (from streamlit) (0.10.2)\n",
            "Requirement already satisfied: tornado!=6.5.0,<7,>=6.0.3 in /usr/local/lib/python3.12/dist-packages (from streamlit) (6.5.1)\n",
            "Requirement already satisfied: typing-extensions<5,>=4.10.0 in /usr/local/lib/python3.12/dist-packages (from streamlit) (4.15.0)\n",
            "Requirement already satisfied: watchdog<7,>=2.1.5 in /usr/local/lib/python3.12/dist-packages (from streamlit) (6.0.0)\n",
            "Requirement already satisfied: jinja2 in /usr/local/lib/python3.12/dist-packages (from streamlit_folium) (3.1.6)\n",
            "Requirement already satisfied: branca in /usr/local/lib/python3.12/dist-packages (from streamlit_folium) (0.8.2)\n",
            "Requirement already satisfied: filelock in /usr/local/lib/python3.12/dist-packages (from transformers) (3.25.2)\n",
            "Requirement already satisfied: huggingface-hub<2.0,>=1.3.0 in /usr/local/lib/python3.12/dist-packages (from transformers) (1.10.1)\n",
            "Requirement already satisfied: pyyaml>=5.1 in /usr/local/lib/python3.12/dist-packages (from transformers) (6.0.3)\n",
            "Requirement already satisfied: regex!=2019.12.17 in /usr/local/lib/python3.12/dist-packages (from transformers) (2025.11.3)\n",
            "Requirement already satisfied: tokenizers<=0.23.0,>=0.22.0 in /usr/local/lib/python3.12/dist-packages (from transformers) (0.22.2)\n",
            "Requirement already satisfied: typer-slim in /usr/local/lib/python3.12/dist-packages (from transformers) (0.24.0)\n",
            "Requirement already satisfied: safetensors>=0.4.3 in /usr/local/lib/python3.12/dist-packages (from transformers) (0.7.0)\n",
            "Requirement already satisfied: tqdm>=4.27 in /usr/local/lib/python3.12/dist-packages (from transformers) (4.67.3)\n",
            "Requirement already satisfied: setuptools in /usr/local/lib/python3.12/dist-packages (from torch) (75.2.0)\n",
            "Requirement already satisfied: sympy>=1.13.3 in /usr/local/lib/python3.12/dist-packages (from torch) (1.14.0)\n",
            "Requirement already satisfied: networkx>=2.5.1 in /usr/local/lib/python3.12/dist-packages (from torch) (3.6.1)\n",
            "Requirement already satisfied: fsspec>=0.8.5 in /usr/local/lib/python3.12/dist-packages (from torch) (2025.3.0)\n",
            "Requirement already satisfied: python-dateutil>=2.8.2 in /usr/local/lib/python3.12/dist-packages (from pandas) (2.9.0.post0)\n",
            "Requirement already satisfied: pytz>=2020.1 in /usr/local/lib/python3.12/dist-packages (from pandas) (2025.2)\n",
            "Requirement already satisfied: tzdata>=2022.7 in /usr/local/lib/python3.12/dist-packages (from pandas) (2026.1)\n",
            "Requirement already satisfied: charset_normalizer<4,>=2 in /usr/local/lib/python3.12/dist-packages (from requests) (3.4.7)\n",
            "Requirement already satisfied: idna<4,>=2.5 in /usr/local/lib/python3.12/dist-packages (from requests) (3.11)\n",
            "Requirement already satisfied: urllib3<3,>=1.21.1 in /usr/local/lib/python3.12/dist-packages (from requests) (2.5.0)\n",
            "Requirement already satisfied: certifi>=2017.4.17 in /usr/local/lib/python3.12/dist-packages (from requests) (2026.2.25)\n",
            "Requirement already satisfied: xyzservices in /usr/local/lib/python3.12/dist-packages (from folium) (2026.3.0)\n",
            "Requirement already satisfied: jsonschema>=3.0 in /usr/local/lib/python3.12/dist-packages (from altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (4.26.0)\n",
            "Requirement already satisfied: narwhals>=1.14.2 in /usr/local/lib/python3.12/dist-packages (from altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (2.19.0)\n",
            "Requirement already satisfied: gitdb<5,>=4.0.1 in /usr/local/lib/python3.12/dist-packages (from gitpython!=3.1.19,<4,>=3.0.7->streamlit) (4.0.12)\n",
            "Requirement already satisfied: hf-xet<2.0.0,>=1.4.3 in /usr/local/lib/python3.12/dist-packages (from huggingface-hub<2.0,>=1.3.0->transformers) (1.4.3)\n",
            "Requirement already satisfied: httpx<1,>=0.23.0 in /usr/local/lib/python3.12/dist-packages (from huggingface-hub<2.0,>=1.3.0->transformers) (0.28.1)\n",
            "Requirement already satisfied: typer in /usr/local/lib/python3.12/dist-packages (from huggingface-hub<2.0,>=1.3.0->transformers) (0.24.1)\n",
            "Requirement already satisfied: MarkupSafe>=2.0 in /usr/local/lib/python3.12/dist-packages (from jinja2->streamlit_folium) (3.0.3)\n",
            "Requirement already satisfied: six>=1.5 in /usr/local/lib/python3.12/dist-packages (from python-dateutil>=2.8.2->pandas) (1.17.0)\n",
            "Requirement already satisfied: mpmath<1.4,>=1.1.0 in /usr/local/lib/python3.12/dist-packages (from sympy>=1.13.3->torch) (1.3.0)\n",
            "Requirement already satisfied: smmap<6,>=3.0.1 in /usr/local/lib/python3.12/dist-packages (from gitdb<5,>=4.0.1->gitpython!=3.1.19,<4,>=3.0.7->streamlit) (5.0.3)\n",
            "Requirement already satisfied: anyio in /usr/local/lib/python3.12/dist-packages (from httpx<1,>=0.23.0->huggingface-hub<2.0,>=1.3.0->transformers) (4.13.0)\n",
            "Requirement already satisfied: httpcore==1.* in /usr/local/lib/python3.12/dist-packages (from httpx<1,>=0.23.0->huggingface-hub<2.0,>=1.3.0->transformers) (1.0.9)\n",
            "Requirement already satisfied: h11>=0.16 in /usr/local/lib/python3.12/dist-packages (from httpcore==1.*->httpx<1,>=0.23.0->huggingface-hub<2.0,>=1.3.0->transformers) (0.16.0)\n",
            "Requirement already satisfied: attrs>=22.2.0 in /usr/local/lib/python3.12/dist-packages (from jsonschema>=3.0->altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (26.1.0)\n",
            "Requirement already satisfied: jsonschema-specifications>=2023.03.6 in /usr/local/lib/python3.12/dist-packages (from jsonschema>=3.0->altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (2025.9.1)\n",
            "Requirement already satisfied: referencing>=0.28.4 in /usr/local/lib/python3.12/dist-packages (from jsonschema>=3.0->altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (0.37.0)\n",
            "Requirement already satisfied: rpds-py>=0.25.0 in /usr/local/lib/python3.12/dist-packages (from jsonschema>=3.0->altair!=5.4.0,!=5.4.1,<7,>=4.0->streamlit) (0.30.0)\n",
            "Requirement already satisfied: shellingham>=1.3.0 in /usr/local/lib/python3.12/dist-packages (from typer->huggingface-hub<2.0,>=1.3.0->transformers) (1.5.4)\n",
            "Requirement already satisfied: rich>=12.3.0 in /usr/local/lib/python3.12/dist-packages (from typer->huggingface-hub<2.0,>=1.3.0->transformers) (13.9.4)\n",
            "Requirement already satisfied: annotated-doc>=0.0.2 in /usr/local/lib/python3.12/dist-packages (from typer->huggingface-hub<2.0,>=1.3.0->transformers) (0.0.4)\n",
            "Requirement already satisfied: markdown-it-py>=2.2.0 in /usr/local/lib/python3.12/dist-packages (from rich>=12.3.0->typer->huggingface-hub<2.0,>=1.3.0->transformers) (4.0.0)\n",
            "Requirement already satisfied: pygments<3.0.0,>=2.13.0 in /usr/local/lib/python3.12/dist-packages (from rich>=12.3.0->typer->huggingface-hub<2.0,>=1.3.0->transformers) (2.20.0)\n",
            "Requirement already satisfied: mdurl~=0.1 in /usr/local/lib/python3.12/dist-packages (from markdown-it-py>=2.2.0->rich>=12.3.0->typer->huggingface-hub<2.0,>=1.3.0->transformers) (0.1.2)\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import streamlit as st\n",
        "import pandas as pd\n",
        "import requests\n",
        "import folium\n",
        "from streamlit_folium import st_folium\n",
        "from transformers import pipeline\n",
        "import torch\n",
        "import numpy as np\n"
      ],
      "metadata": {
        "id": "Mme893SszWlf"
      },
      "execution_count": 11,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "# ---------------------------------------------------------\n",
        "# 1. Configuration and Security Initialization\n",
        "# ---------------------------------------------------------\n",
        "st.set_page_config(page_title=\"Global Geopolitical Risk Hub\", layout=\"wide\")\n",
        "\n",
        "# Check authentication state (SSO integration point)\n",
        "if 'authenticated' not in st.session_state:\n",
        "    st.session_state.authenticated = False\n",
        "\n",
        "if not st.session_state.authenticated:\n",
        "    st.title(\"Geopolitical Intelligence Portal\")\n",
        "    st.warning(\"Enterprise Single Sign-On Required.\")\n",
        "    if st.button(\"Login via Corporate SSO (SAML)\"):\n",
        "        # Integration point for Descope/Okta/Azure AD redirect\n",
        "        st.session_state.authenticated = True\n",
        "        st.experimental_rerun()\n",
        "    st.stop()\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "0jZvImKmzeF3",
        "outputId": "f21b1e0f-e5e3-43fb-ca12-060c51983459"
      },
      "execution_count": 12,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stderr",
          "text": [
            "2026-04-26 21:59:24.513 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.520 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.525 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.532 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.533 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.539 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.542 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.544 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.550 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.552 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.557 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.562 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.567 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.569 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.570 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 21:59:24.577 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# ---------------------------------------------------------\n",
        "# 2. Data Acquisition Pipelines\n",
        "# ---------------------------------------------------------\n",
        "@st.cache_data(ttl=3600)\n",
        "def fetch_acled_conflict_data(country=\"Colombia\", days=30):\n",
        "    \"\"\"\n",
        "    Ingests empirical physical violence data from ACLED REST API.\n",
        "    \"\"\"\n",
        "    # Note: In production, API keys are stored in st.secrets\n",
        "    url = f\"https://acleddata.com/api/acled/read?_format=json&country={country}&limit=500\"\n",
        "    try:\n",
        "        response = requests.get(url, timeout=10)\n",
        "        data = response.json().get('data',)\n",
        "        df = pd.DataFrame(data)\n",
        "        # Filter for severe kinetic events\n",
        "        if not df.empty:\n",
        "            df = df[df['event_type'].isin()]\n",
        "        return df\n",
        "    except Exception as e:\n",
        "        st.error(f\"ACLED Ingestion Failure: {e}\")\n",
        "        return pd.DataFrame()"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "sBmzq6zrzeJI",
        "outputId": "a6ec1298-ff51-4ad7-dae4-782c22ac5339"
      },
      "execution_count": 13,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stderr",
          "text": [
            "2026-04-26 21:59:38.201 No runtime found, using MemoryCacheStorageManager\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "@st.cache_data(ttl=1800)\n",
        "def fetch_gnews_sentiment_corpus(query=\"Colombia AND (threat OR violence OR sanction OR unrest)\"):\n",
        "    \"\"\"\n",
        "    Ingests live OSINT media narratives via GNews API.\n",
        "    \"\"\"\n",
        "    # Using public key structure for demonstration\n",
        "    api_key = st.secrets.get(\"GNEWS_API_KEY\", \"DEMO_KEY\")\n",
        "    url = f\"https://gnews.io/api/v4/search?q={query}&lang=en&max=50&apikey={api_key}\"\n",
        "    try:\n",
        "        response = requests.get(url, timeout=10)\n",
        "        articles = response.json().get('articles',)\n",
        "        return pd.DataFrame(articles)\n",
        "    except Exception as e:\n",
        "        return pd.DataFrame()\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "hO8IkgI8zeMg",
        "outputId": "1f251df3-c8e4-458b-e81c-cb376cc5b120"
      },
      "execution_count": 14,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stderr",
          "text": [
            "2026-04-26 21:59:51.569 No runtime found, using MemoryCacheStorageManager\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "# ---------------------------------------------------------\n",
        "# 3. Machine Learning & Algorithm Engine\n",
        "# ---------------------------------------------------------\n",
        "@st.cache_resource\n",
        "def load_sentiment_model():\n",
        "    \"\"\"\n",
        "    Loads HuggingFace Multilingual Transformer for NLP Analysis.\n",
        "    \"\"\"\n",
        "    device = 0 if torch.cuda.is_available() else -1\n",
        "    return pipeline(\"text-classification\", model=\"tabularisai/multilingual-sentiment-analysis\", device=device)\n",
        "\n",
        "def calculate_asymmetric_sentiment(texts, model):\n",
        "    \"\"\"\n",
        "    Evaluates text corpus and applies 1.5x asymmetric weight to negative news.\n",
        "    \"\"\"\n",
        "    scores = []\n",
        "    for text in texts:\n",
        "        # Truncate to maximum token length for the transformer\n",
        "        result = model(text[:512])\n",
        "        label = result['label'].lower()\n",
        "        confidence = result['score']\n",
        "\n",
        "        # Asymmetric risk penalty\n",
        "        if 'negative' in label:\n",
        "            adjusted_score = confidence * 1.5\n",
        "        elif 'positive' in label:\n",
        "            adjusted_score = -confidence\n",
        "        else:\n",
        "            adjusted_score = 0.0\n",
        "\n",
        "        scores.append(adjusted_score)\n",
        "    return scores"
      ],
      "metadata": {
        "id": "w5k4nEDnzePn"
      },
      "execution_count": 16,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "def calculate_composite_risk(sentiment_df, acled_df, vdem_mpi=0.65):\n",
        "    \"\"\"\n",
        "    Synthesizes the Composite Geopolitical Risk Score (CGRS).\n",
        "    Formula: 0.35(Sentiment) + 0.35(Conflict) + 0.15(Logistics) + 0.15(V-Dem Instability)\n",
        "    \"\"\"\n",
        "    # 1. Sentiment Component\n",
        "    if not sentiment_df.empty:\n",
        "        avg_sentiment = np.mean(sentiment_df)\n",
        "        sentiment_component = min(max((avg_sentiment * 100) / 1.5, 0), 100) # Normalize to 0-100\n",
        "    else:\n",
        "        sentiment_component = 0\n",
        "\n",
        "    # 2. Physical Conflict Component (Log-scaled to prevent extreme skew)\n",
        "    if not acled_df.empty:\n",
        "        conflict_count = len(acled_df)\n",
        "        conflict_component = min((np.log1p(conflict_count) / np.log1p(500)) * 100, 100)\n",
        "    else:\n",
        "        conflict_component = 0\n",
        "\n",
        "    # 3. Macro-Political Baseline (V-Dem)\n",
        "    vdem_component = (1 - vdem_mpi) * 100\n",
        "\n",
        "    # Assume Logistical Friction is 50 for this calculation module\n",
        "    logistics_component = 50\n",
        "\n",
        "    cgrs = (0.35 * sentiment_component) + (0.35 * conflict_component) + (0.15 * logistics_component) + (0.15 * vdem_component)\n",
        "    return round(cgrs, 2)\n"
      ],
      "metadata": {
        "id": "HRb_PBgUzeVB"
      },
      "execution_count": 17,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "# ---------------------------------------------------------\n",
        "# 4. Streamlit User Interface and Visualization\n",
        "# ---------------------------------------------------------\n",
        "st.title(\"🌍 Geopolitical Risk Intelligence Hub\")\n",
        "st.markdown(\"Real-time situational awareness and predictive analytics for global manufacturing operations.\")\n",
        "\n",
        "# Sidebar Controls\n",
        "st.sidebar.header(\"Operational Parameters\")\n",
        "# Fixed: Added options to the selectbox\n",
        "selected_region = st.sidebar.selectbox(\"Select Geofence Target\", options=[\"Colombia\", \"Brazil\", \"Mexico\", \"United States\", \"China\", \"Russia\", \"Other\"])\n",
        "time_window = st.sidebar.slider(\"Lookback Window (Days)\", 1, 90, 30)\n",
        "\n",
        "with st.spinner('Aggregating Global Intelligence Feeds...'):\n",
        "    # Ingest Data\n",
        "    acled_data = fetch_acled_conflict_data(country=\"Colombia\", days=time_window)\n",
        "    news_data = fetch_gnews_sentiment_corpus()\n",
        "\n",
        "    # Process Machine Learning\n",
        "    if not news_data.empty:\n",
        "        nlp_model = load_sentiment_model()\n",
        "        # news_data now becomes a list of scores\n",
        "        news_data = calculate_asymmetric_sentiment(news_data['description'], nlp_model)\n",
        "\n",
        "    # Calculate Final Index\n",
        "    cgrs_score = calculate_composite_risk(news_data, acled_data)\n",
        "\n",
        "# Render Top-Level Metrics\n",
        "st.markdown(\"### Executive Threat Summary\")\n",
        "col1, col2, col3, col4 = st.columns(4)\n",
        "col1.metric(\"Composite Risk Score (CGRS)\", f\"{cgrs_score} / 100\", \"+4.2 Escalating\", delta_color=\"inverse\")\n",
        "col2.metric(\"Kinetic Events (ACLED)\", len(acled_data), \"Verified Conflicts\")\n",
        "# Fixed: Corrected syntax for counting positive scores from a list\n",
        "col3.metric(\"Negative Media Vectors\", len([score for score in news_data if score > 0]) if isinstance(news_data, list) and news_data else 0, \"Transformer Identified\")\n",
        "col4.metric(\"Supply Chain Status\", \"Friction Detected\", \"Port Blockades Active\")\n",
        "\n",
        "# Geospatial Rendering\n",
        "st.markdown(\"### Asset Proximity to Kinetic Conflict Zones\")\n",
        "st.markdown(\"Visualizing ACLED empirical violence events bounded against the Bogota manufacturing facility. Red radii indicate 5km exposure zones for explosive/remote violence.\")\n",
        "\n",
        "m = folium.Map(location=[4.6815, -74.0443], zoom_start=6, tiles=\"CartoDB dark_matter\")\n",
        "\n",
        "# Plot the Abbott Corporate Asset\n",
        "folium.Marker(\n",
        "    [4.6833, -74.0435],\n",
        "    popup=\"Abbott Bogota Facility (Calle 100 # 9A-45)\",\n",
        "    icon=folium.Icon(color=\"blue\", icon=\"briefcase\")\n",
        ").add_to(m)\n",
        "\n",
        "# Render Conflict Heatmap Data\n",
        "if not acled_data.empty and 'latitude' in acled_data.columns:\n",
        "    for idx, row in acled_data.iterrows():\n",
        "        try:\n",
        "            folium.CircleMarker(\n",
        "                location=[float(row['latitude']), float(row['longitude'])],\n",
        "                radius=5, # 5km empirical exposure radius\n",
        "                popup=f\"{row['event_type']}: {row.get('fatalities', 0)} Fatalities\",\n",
        "                color=\"red\" if row['event_type'] == 'Explosions/remote violence' else \"orange\",\n",
        "                fill=True,\n",
        "                fill_opacity=0.6\n",
        "            ).add_to(m)\n",
        "        except:\n",
        "            continue\n",
        "\n",
        "st_folium(m, width=1400, height=500)\n",
        "\n",
        "# Intelligence Feed Rendering\n",
        "st.markdown(\"### Processed OSINT Narrative Intelligence\")\n",
        "# news_data is a list of scores here after calculate_asymmetric_sentiment\n",
        "if isinstance(news_data, list) and news_data:\n",
        "    # Fixed: Correctly create DataFrame from list of scores\n",
        "    display_df = pd.DataFrame({'Asymmetric_Risk_Score': news_data})\n",
        "    # Assuming original news_data (before sentiment processing) had 'source' column\n",
        "    # If not, this part needs more context. For now, we will create a dummy 'source' if missing.\n",
        "    if 'source' not in display_df.columns and not news_data.empty and 'source' in news_data.columns:\n",
        "        display_df['source'] = news_data['source'].apply(lambda x: x.get('name') if isinstance(x, dict) else x)\n",
        "    elif 'source' not in display_df.columns:\n",
        "        display_df['source'] = 'GNews Article'\n",
        "    st.dataframe(display_df.sort_values(by='Asymmetric_Risk_Score', ascending=False), use_container_width=True)\n",
        "else:\n",
        "    st.info(\"No active media threats detected in the current polling window.\")\n",
        "\n",
        "st.sidebar.markdown(\"---\")\n",
        "st.sidebar.info(\"Powered by ACLED, OpenSanctions, GNews API, and HuggingFace NLP.\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "ktH8-lS8zeZP",
        "outputId": "600a7570-d208-473b-872d-b20d90fc0e9e"
      },
      "execution_count": 21,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stderr",
          "text": [
            "2026-04-26 22:07:58.767 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.770 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.772 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.773 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.775 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.776 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.779 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.780 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.781 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.782 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.783 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.784 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.785 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.786 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.788 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.789 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.790 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.791 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.791 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.792 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.794 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.794 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.795 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.798 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.799 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.800 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.801 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.802 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.803 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.804 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.805 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.806 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.808 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.808 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.810 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.811 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.811 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.813 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.814 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.815 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.816 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.817 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.818 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.819 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.820 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.821 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.822 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.824 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.824 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.860 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.861 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.862 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.862 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.863 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.864 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.865 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.866 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.867 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.868 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.869 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.869 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.870 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.871 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.872 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.873 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
            "2026-04-26 22:07:58.874 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
          ]
        },
        {
          "output_type": "execute_result",
          "data": {
            "text/plain": [
              "DeltaGenerator(_root_container=1, _parent=DeltaGenerator())"
            ]
          },
          "metadata": {},
          "execution_count": 21
        }
      ]
    }
  ]
}