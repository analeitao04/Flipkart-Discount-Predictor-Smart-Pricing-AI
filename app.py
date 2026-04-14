import streamlit as st
import pandas as pd
import joblib
import numpy as np

# 1. Carregar o modelo e as colunas
model = joblib.load('flipkart_discount_predictor.pkl')
model_columns = joblib.load('model_columns.pkl')

st.set_page_config(page_title="Flipkart Discount Predictor", page_icon="🛍️")

st.title("🛍️ Flipkart Smart Pricing AI")
st.markdown("Enter product details below to get the **optimal market discount** suggestion.")

# 2. Criar os inputs para o utilizador
col1, col2 = st.columns(2)

with col1:
    actual_price = st.number_input("Actual Price (₹)", min_value=1.0, value=1000.0)
    # Extrair categorias e marcas das colunas do modelo para o menu
    categories = [c.replace('category_', '') for c in model_columns if c.startswith('category_')]
    category = st.selectbox("Product Category", sorted(categories))

with col2:
    brands = [b.replace('brand_', '') for b in model_columns if b.startswith('brand_')]
    brand = st.selectbox("Brand", sorted(brands))
    
    # Simular os tiers de preço como fizemos no treino
    price_tier = "Budget" if actual_price < 500 else "Mid-Range" if actual_price < 2000 else "Premium"
    st.info(f"Price Tier: {price_tier}")

# 3. Preparar os dados para a previsão
if st.button("Predict Optimal Discount"):
    # Criar um DataFrame com uma linha de zeros
    input_data = pd.DataFrame(0, index=[0], columns=model_columns)
    
    # Preencher os valores numéricos
    input_data['actual_price'] = actual_price
    
    # Ativar as colunas binárias (One-Hot Encoding manual)
    if f'category_{category}' in model_columns:
        input_data[f'category_{category}'] = 1
    if f'brand_{brand}' in model_columns:
        input_data[f'brand_{brand}'] = 1
    if f'price_tier_{price_tier}' in model_columns:
        input_data[f'price_tier_{price_tier}'] = 1
        
    # 4. Fazer a previsão
    prediction = model.predict(input_data)[0]
    
    # 5. Mostrar o resultado
    st.success(f"### Suggested Discount: {prediction:.2f}%")
    st.metric("Final Selling Price (Estimated)", f"₹{actual_price * (1 - prediction/100):.2f}")
