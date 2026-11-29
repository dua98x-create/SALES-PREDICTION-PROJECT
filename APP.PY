st.title("Scikit learn regression model")
TV=st.number_input("Enter tv budget")
Radio=st.number_input("enter radio budget")
Newspaper=st.number_input("Enter newspaper budget")


 #making button
if st.button("predict"):
    features=np.array([[TV_budget,Newspaper_budget,Radio_budget]])
    results=lr.predict(features)
    st.write("Predicted_sales",results[0])



