import streamlit as st
import streamlit.components.v1 as components
import recommendation
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import rating_prediction
import torch
# Page config
st.set_page_config(page_title="Restaurant Insights", layout="wide")

# Sidebar menu
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["📊 Power BI Dashboard", "⭐ Rating Predictor", "🍽️ Restaurant Recommender"])

# 1. Power BI Dashboard
if page == "📊 Power BI Dashboard":
    st.title("Power BI Dashboard")
    
    # Replace with your actual Power BI embed URL
    powerbi_url = "https://app.powerbi.com/view?r=eyJrIjoiM2IzMjI4YzktYjA3Ny00NjhmLWEyZGEtYTMxZGI3N2YwOTRkIiwidCI6IjkxMzgwNTNlLTZjMWEtNDcxZS1hMGRiLWQ0ZWQyNTk5ZGVmNCJ9"  # Replace with your URL

    # Embed in iframe
    components.html(
        f'<iframe width="1000" height="600" src="{powerbi_url}" frameborder="0" allowFullScreen="true"></iframe>',
        height=620
    )

# 2. Rating Predictor
elif page == "⭐ Rating Predictor":
    cost_for_two = st.number_input("Cost For Two (in USD)", min_value=1.0, max_value=50000.0, value=50.0, step=1.0)

    # 2. Has Online Delivery
    has_online_delivery = st.selectbox("Has Online Delivery?", ["No", "Yes"])
    has_online_delivery = 1 if has_online_delivery == "Yes" else 0

    # 3. Has Table Booking
    has_table_booking = st.selectbox("Has Table Booking?", ["No", "Yes"])
    has_table_booking = 1 if has_table_booking == "Yes" else 0

    # 4. Is Delivering Now
    is_delivering_now = st.selectbox("Is Delivering Now?", ["No", "Yes"])
    is_delivering_now = 1 if is_delivering_now == "Yes" else 0

    # 5. New Price Range Num
    price_range_labels = ["Affordable", "Economical", "Mid Range", "Premium", "Luxury"]
    price_range_map = {label: i+1 for i, label in enumerate(price_range_labels)}
    price_range_choice = st.selectbox("Price Range", price_range_labels)
    new_price_range = price_range_map[price_range_choice]

    # 6. Switch to Order Menu
    switch_to_order_menu = st.selectbox("Switch to Order Menu?", ["No", "Yes"])
    switch_to_order_menu = 1 if switch_to_order_menu == "Yes" else 0

    # 7. Num Cuisines
    num_cuisines = st.number_input("Number of Cuisines", min_value=1, max_value=20, value=3)

    # Predict button
    if st.button("Predict Rating"):
        # Prepare input for model
        X_input = torch.tensor([cost_for_two, has_online_delivery, has_table_booking,
                            is_delivering_now, new_price_range, switch_to_order_menu, num_cuisines])
        # Make prediction
        rating_pred = rating_prediction.model_rating(X_input)  # Example placeholder
        rating_pred = rating_pred.item()
        print(rating_pred)
        if rating_pred>2.5:
            st.success(f"Predicted Restaurant Rating: ⭐ {rating_pred:.1f}")
        else: 
            st.warning(f"Predicted Restaurant Rating: ⭐ {rating_pred:.1f}")

# 3. Restaurant Recommender
elif page == "🍽️ Restaurant Recommender":
    st.title("Restaurant Recommendation System")

    user_restaurant = st.selectbox("Choose a restaurant",recommendation.df["Restaurant Name"])
    user_location = st.selectbox("Choose a location",recommendation.df.loc[recommendation.df["Restaurant Name"]==user_restaurant].loc[:,"Locality Verbose"])

    if st.button("Get Recommendations"):
        # Example logic — replace with real recommender
        index_of_rest = recommendation.df.loc[(recommendation.df["Restaurant Name"] == user_restaurant) & (recommendation.df["Locality Verbose"]==user_location)].index.tolist()[0]
        vector = recommendation.df.loc[index_of_rest,"Vector"]
        recommended = ["Burger House", "Pizza Zone", "The Grill House", "Tandoori Junction"]
        vectors = recommendation.vectors
        similarity = cosine_similarity(X=vector.reshape(1,-1),Y=vectors).flatten()
        similarity = list(enumerate(similarity))
        similarity = sorted(similarity,key=lambda x: x[1])[::-1]
        st.subheader("You might also like:")
        count = 0
        for i in similarity:
            if count==5:
                break
            if recommendation.df.loc[i[0],"Restaurant Name"] != user_restaurant:
                st.write(recommendation.df.loc[i[0],"Restaurant Name"]," , ",recommendation.df.loc[i[0],"Locality Verbose"],)
                count+=1