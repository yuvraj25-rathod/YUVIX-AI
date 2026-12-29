
# # # import streamlit as st
# # # # import = library ko include karna
# # # # streamlit = Python se web application banane ki library
# # # # as st = streamlit ko short name st dena

# # # import pandas as pd
# # # # pandas = data manipulation aur analysis ki library
# # # # as pd = pandas ko short name pd dena

# # # from mlxtend.preprocessing import TransactionEncoder
# # # # TransactionEncoder = shopping transactions ko binary format mein convert karta hai

# # # from mlxtend.frequent_patterns import apriori, association_rules
# # # # apriori = frequent itemsets find karta hai
# # # # association_rules = frequent itemsets se association rules generate karta hai


# # # # ------------------------------------------------------------
# # # # 2. PAGE CONFIGURATION
# # # # ------------------------------------------------------------

# # # st.set_page_config(
# # #     page_title="Smart Shopping Recommendation",
# # #     # page_title = browser tab mein application ka naam

# # #     page_icon="🛒",
# # #     # page_icon = browser tab ka icon

# # #     layout="centered"
# # #     # layout = page ka structure
# # #     # centered = content ko center mein display karna
# # # )

# # # st.title("🛒 Smart Shopping Recommendation System")
# # # # st.title() = application ki main heading display karta hai

# # # st.write("Unsupervised Learning using Apriori Algorithm")
# # # # st.write() = text aur other content display karta hai


# # # # ------------------------------------------------------------
# # # # 3. PREVIOUS CUSTOMER TRANSACTIONS
# # # # ------------------------------------------------------------

# # # initial_transactions = [
# # #     ["Milk", "Bread", "Butter"],
# # #     ["Milk", "Bread"],
# # #     ["Bread", "Butter"],
# # #     ["Milk", "Bread", "Butter"],
# # #     ["Milk", "Eggs"],
# # #     ["Bread", "Eggs"],
# # #     ["Milk", "Bread", "Eggs"],
# # #     ["Bread", "Butter", "Eggs"]
# # # ]

# # # # initial_transactions = variable containing previous shopping records
# # # # [] = Python list
# # # # Each inner list = one customer's shopping transaction
# # # # Example: ["Milk", "Bread"] means one customer purchased Milk and Bread

# # # available_items = ["Milk", "Bread", "Butter", "Eggs"]
# # # # available_items = products available for customer selection


# # # # ------------------------------------------------------------
# # # # 4. SESSION STATE
# # # # ------------------------------------------------------------

# # # if "transactions" not in st.session_state:
# # #     # if = condition check karna
# # #     # not in = check karna ki key session state mein exist nahi karti

# # #     st.session_state.transactions = [
# # #         t.copy() for t in initial_transactions
# # #     ]
# # #     # session_state = user session ke beech data preserve karta hai
# # #     # t = current transaction
# # #     # copy() = transaction ki separate copy banana
# # #     # for = loop
# # #     # list comprehension = short syntax mein list create karna

# # # if "cart" not in st.session_state:

# # #     st.session_state.cart = []
# # #     # Empty list create karna
# # #     # Ismein customer ke selected products store honge

# # # if "last_item" not in st.session_state:

# # #     st.session_state.last_item = None
# # #     # None = abhi koi last selected product nahi hai


# # # # ------------------------------------------------------------
# # # # 5. APRIORI ALGORITHM FUNCTION
# # # # ------------------------------------------------------------

# # # def generate_rules(transactions):
# # #     # def = function define karna
# # #     # generate_rules = function name
# # #     # transactions = function parameter

# # #     encoder = TransactionEncoder()
# # #     # TransactionEncoder ka object create karna

# # #     encoded_data = encoder.fit(transactions).transform(transactions)
# # #     # fit() = data mein available products identify karna
# # #     # transform() = transactions ko binary format mein convert karna
# # #     # encoded_data = converted data store karna

# # #     df = pd.DataFrame(
# # #         encoded_data,
# # #         columns=encoder.columns_
# # #     )
# # #     # pd.DataFrame() = Pandas DataFrame create karna
# # #     # columns = column names define karna
# # #     # encoder.columns_ = unique product names
# # #     # df = binary transaction table

# # #     frequent_items = apriori(
# # #         df,
# # #         min_support=0.20,
# # #         use_colnames=True
# # #     )
# # #     # apriori() = frequent itemsets identify karna
# # #     # df = input binary dataset
# # #     # min_support=0.20 = minimum 20% support
# # #     # use_colnames=True = product names use karna

# # #     if frequent_items.empty:
# # #         # empty = check karna ki DataFrame empty hai ya nahi

# # #         return pd.DataFrame()
# # #         # return = function se result bhejna
# # #         # Empty DataFrame return karna

# # #     rules = association_rules(
# # #         frequent_items,
# # #         metric="confidence",
# # #         min_threshold=0.30
# # #     )
# # #     # association_rules() = association rules generate karna
# # #     # frequent_items = Apriori ka output
# # #     # metric = rules evaluate karne ka metric
# # #     # confidence = confidence ke basis par rules select karna
# # #     # min_threshold=0.30 = minimum 30% confidence

# # #     return rules
# # #     # Generated association rules return karna


# # # # ------------------------------------------------------------
# # # # 6. RECOMMENDATION FUNCTION
# # # # ------------------------------------------------------------

# # # def recommend_product(selected_item, rules, cart):
# # #     # selected_item = customer ka last selected product
# # #     # rules = generated association rules
# # #     # cart = customer ke cart mein available products

# # #     recommendations = []
# # #     # Empty list = recommendations store karne ke liye

# # #     if rules.empty:
# # #         return recommendations
# # #         # Agar rules empty hain toh empty recommendations return karo

# # #     for _, rule in rules.iterrows():
# # #         # for = loop
# # #         # iterrows() = DataFrame ki har row par loop chalana
# # #         # _ = index ko ignore karna
# # #         # rule = current row ka data

# # #         antecedents = rule["antecedents"]
# # #         # antecedents = association rule ka left-hand side
# # #         # Example: Milk -> Bread mein Milk antecedent hai

# # #         consequents = rule["consequents"]
# # #         # consequents = association rule ka right-hand side
# # #         # Example: Milk -> Bread mein Bread consequent hai

# # #         if antecedents.issubset(set(cart)):
# # #             # issubset() = check karna ki antecedent ke saare products
# # #             # customer ke cart mein present hain ya nahi
# # #             # set(cart) = cart ko set mein convert karna

# # #             for product in consequents:
# # #                 # Consequent ke har product par loop chalana

# # #                 if product not in cart:
# # #                     # Check karna ki product cart mein already nahi hai

# # #                     recommendations.append(
# # #                         (product, rule["confidence"], rule["lift"])
# # #                     )
# # #                     # append() = list ke end mein item add karna
# # #                     # Tuple mein product, confidence aur lift store karna

# # #     recommendations.sort(
# # #         key=lambda x: x[1],
# # #         reverse=True
# # #     )
# # #     # sort() = recommendations ko sort karna
# # #     # key = sorting kis value ke basis par hogi
# # #     # lambda = anonymous function
# # #     # x[1] = tuple ka second element, yani confidence
# # #     # reverse=True = highest confidence first

# # #     unique_recommendations = {}
# # #     # Empty dictionary = unique products store karne ke liye

# # #     for product, confidence, lift in recommendations:
# # #         # Tuple unpacking = tuple ki values ko variables mein divide karna

# # #         if product not in unique_recommendations:
# # #             # Duplicate product check karna

# # #             unique_recommendations[product] = (
# # #                 confidence,
# # #                 lift
# # #             )
# # #             # Dictionary mein product ko key aur confidence/lift ko value banana

# # #     return unique_recommendations
# # #     # Final recommendations return karna


# # # # ------------------------------------------------------------
# # # # 7. CUSTOMER INPUT
# # # # ------------------------------------------------------------

# # # st.subheader("Select Your Shopping Product")
# # # # subheader() = subsection heading display karna

# # # selected_item = st.selectbox(
# # #     "What would you like to buy?",
# # #     available_items
# # # )
# # # # selectbox() = dropdown create karna
# # # # First argument = dropdown ka label
# # # # Second argument = dropdown ke options
# # # # selected_item = user ka selected product


# # # # ------------------------------------------------------------
# # # # 8. ADD PRODUCT TO CART
# # # # ------------------------------------------------------------

# # # if st.button("Add to Cart"):
# # #     # button() = clickable button create karna
# # #     # Button click hone par condition True hoti hai

# # #     if selected_item not in st.session_state.cart:
# # #         # Check karna ki product cart mein already nahi hai

# # #         st.session_state.cart.append(selected_item)
# # #         # Selected product ko cart mein add karna

# # #         st.session_state.last_item = selected_item
# # #         # Last selected product update karna

# # #         st.success(f"{selected_item} added to cart!")
# # #         # success() = green success message
# # #         # f-string = string ke andar variable ki value insert karna

# # #     else:

# # #         st.warning("Product already exists in cart.")
# # #         # warning() = warning message display karna


# # # # ------------------------------------------------------------
# # # # 9. GENERATE RECOMMENDATIONS
# # # # ------------------------------------------------------------

# # # if st.session_state.last_item:
# # #     # Check karna ki last selected product available hai ya nahi

# # #     st.subheader("🤖 Recommended Products")
# # #     # Recommendation section heading

# # #     rules = generate_rules(
# # #         st.session_state.transactions
# # #     )
# # #     # generate_rules() function call karna
# # #     # Current transaction history input dena

# # #     suggestions = recommend_product(
# # #         st.session_state.last_item,
# # #         rules,
# # #         st.session_state.cart
# # #     )
# # #     # recommend_product() function call karna
# # #     # Last product, rules aur cart pass karna

# # #     if suggestions:
# # #         # Check karna ki recommendations available hain ya nahi

# # #         for product, (confidence, lift) in suggestions.items():
# # #             # items() = dictionary ki key-value pairs return karna
# # #             # product = recommended product
# # #             # confidence = confidence value
# # #             # lift = lift value

# # #             st.write(f"🛍️ **{product}**")
# # #             # Recommended product display karna

# # #             st.caption(
# # #                 f"Confidence: {confidence:.2%} | Lift: {lift:.2f}"
# # #             )
# # #             # caption() = small text display karna
# # #             # :.2% = percentage with 2 decimal places
# # #             # :.2f = decimal number with 2 decimal places

# # #         recommended_product = st.selectbox(
# # #             "Choose recommended product",
# # #             list(suggestions.keys())
# # #         )
# # #         # keys() = dictionary ki keys return karna
# # #         # list() = keys ko list mein convert karna
# # #         # Dropdown mein recommended products display karna

# # #         if st.button("Add Recommended Product"):
# # #             # Recommended product add karne ka button

# # #             st.session_state.cart.append(
# # #                 recommended_product
# # #             )
# # #             # Recommended product ko cart mein add karna

# # #             st.session_state.last_item = recommended_product
# # #             # Last item update karna

# # #             st.rerun()
# # #             # Application ko rerun karna
# # #             # Updated cart aur recommendations display karna

# # #     else:

# # #         st.info("No suitable recommendations found.")
# # #         # info() = information message display karna


# # # # ------------------------------------------------------------
# # # # 10. SHOPPING CART
# # # # ------------------------------------------------------------

# # # st.divider()
# # # # divider() = horizontal line display karna

# # # st.subheader("🛒 Shopping Cart")
# # # # Shopping cart heading

# # # if st.session_state.cart:
# # #     # Check karna ki cart empty nahi hai

# # #     for product in st.session_state.cart:
# # #         # Cart ke har product par loop chalana

# # #         st.write(f"✅ {product}")
# # #         # Product display karna

# # #     st.write(
# # #         f"Total Items: {len(st.session_state.cart)}"
# # #     )
# # #     # len() = cart mein total products count karna

# # #     if st.button("Complete Purchase"):
# # #         # Purchase complete karne ka button

# # #         st.session_state.transactions.append(
# # #             st.session_state.cart.copy()
# # #         )
# # #         # Current cart ki copy transaction history mein add karna
# # #         # append() = new transaction add karna
# # #         # copy() = cart ki separate copy banana

# # #         st.session_state.cart = []
# # #         # Cart empty karna

# # #         st.session_state.last_item = None
# # #         # Last item reset karna

# # #         st.success("Purchase completed successfully!")
# # #         # Success message display karna

# # #         st.rerun()
# # #         # Application rerun karna

# # # else:

# # #     st.info("Your cart is empty.")
# # #     # Cart empty hone par message display karna


# # # # ------------------------------------------------------------
# # # # 11. SHOW APRIORI ASSOCIATION RULES
# # # # ------------------------------------------------------------

# # # with st.expander("View Apriori Association Rules"):
# # #     # expander() = expandable/collapsible section
# # #     # with = expander ke andar content define karna

# # #     rules = generate_rules(
# # #         st.session_state.transactions
# # #     )
# # #     # Current transactions se association rules generate karna

# # #     if not rules.empty:
# # #         # Check karna ki rules available hain ya nahi

# # #         display_rules = rules.copy()
# # #         # Original rules ki copy create karna

# # #         display_rules["antecedents"] = (
# # #             display_rules["antecedents"].apply(
# # #                 lambda x: ", ".join(sorted(x))
# # #             )
# # #         )
# # #         # apply() = column ke har element par function lagana
# # #         # lambda = anonymous function
# # #         # sorted() = products ko alphabetical order mein arrange karna
# # #         # join() = products ko comma separated string banana
# # #         # Example: {"Milk", "Bread"} -> "Bread, Milk"

# # #         display_rules["consequents"] = (
# # #             display_rules["consequents"].apply(
# # #                 lambda x: ", ".join(sorted(x))
# # #             )
# # #         )
# # #         # Consequents column ko bhi readable format mein convert karna

# # #         st.dataframe(
# # #             display_rules[
# # #                 [
# # #                     "antecedents",
# # #                     "consequents",
# # #                     "support",
# # #                     "confidence",
# # #                     "lift"
# # #                 ]
# # #             ],
# # #             use_container_width=True
# # #         )
# # #         # dataframe() = interactive table display karna
# # #         # Selected columns show karna
# # #         # use_container_width=True = available width use karna

# # #     else:

# # #         st.info("No association rules generated.")
# # #         # Agar rules nahi hain toh information display karna


# # # # ------------------------------------------------------------
# # # # 12. TRANSACTION HISTORY
# # # # ------------------------------------------------------------

# # # with st.expander("View Transaction History"):
# # #     # Transaction history ke liye expandable section

# # #     st.write(st.session_state.transactions)
# # #     # Current session ki complete transaction history display karna


# # # # ============================================================
# # # # END OF PROJECT
# # # # ============================================================



# # # ============== 28/12/2026 LLM ===================

# # from ollama import chat
# # print("Welcome to AI Coding Tutor !")

# # role=input("what do you want explore:")
# # messages=[{
# #     "role":"system",
# #     "content":role}]


# # while True:
# #     question=input("\nAsk Your question (Exit to Stop): ")

# #     question = " ".join(question.split())
        
# #     if "developed you" in question.lower():
# #                 print("\nAI Answer:")
# #                 print("I was developed by Yuvraj Rathod on 28/12/2026 using Python, Streamlit, Ollama, and Llama 3.2.")
# #                 continue
# #     if question.lower()=="exit":
# #         print("Goodbye!")
# #         break

# #     messages.append({
# #     "role":"user",
# #     "content":question
# # })

# #     response = chat(
# #     model ="llama3.2:3b",
# #     messages=messages,
# #     stream=True,
# #     options={"num_predict":300},
# #     keep_alive="5m"
# # )

# #     print("\nAI Answer:")

# #     answer = ""

# #     for chunk in response:
# #         text = chunk.message.content
# #         print(text,end="",flush=True)
# #         answer +=text

# #     messages.append({
# #     "role":"assistant",
# #     "content":answer
# # })


# #     print()


# from ollama import chat
# import streamlit as st

# st.set_page_config( page_icon="😊",  page_title="Rasmalai",
#  layout="wide"
# )

# st.title(" Sastra-welcome to AI Chat Bot")

# st.subheader("Ask anything that's inside your mind")
# st.write("It gives replies sweeter than Rasmalai 🍬")
# st.divider()
# a = st.text_input("Enter your instructions:")
# if "messages" not in st.session_state:
#     st.session_state.messages = []
# for msg in st.session_state.messages:
#     with st.chat_message(msg["role"]):
#         st.write(msg["content"])
# b = st.chat_input("Ask your question...")
# if a:
#     st.session_state.messages.append({
#         "role": "user",
#         "content": b
#     })
#     messages = [
#         {"role": "system", "content": a}
#     ] + st.session_state.messages

#     response = chat(
#         model="llama3.2:3b",
#         messages=messages,
#         stream=True
#     )
#     answer = response.message.content
#     st.session_state.messages.append
#     ({
#         "role": "assistant",
#         "content": answer
#     })
# st.rerun()

import streamlit as st
from groq import Groq
from pathlib import Path
import base64

# Page Configuration
st.set_page_config(
    page_title="YUVIX AI",
    page_icon="🤖",
    layout="wide"
)

# Groq API Connection
client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)


# CSS Design
st.markdown(f"""
<style>

h1, h2, h3 {{
    text-align: left !important;
}}


.stChatInput {{
    position: fixed !important;
    bottom: 0 !important;
    left: 0 !important;
    width: 100% !important;
    padding: 10px 20px !important;
    background: transparent !important;
    z-index: 999 !important;
    box-sizing: border-box !important;
}}

.stChatInput > div {{
    max-width: 900px !important;
    width: 100% !important;
    margin: auto !important;
}}

.stChatInput textarea {{
    min-height: 80px !important;
    max-height: 150px !important;
    font-size: 17px !important;
}}

.main .block-container {{
    padding-bottom: 120px !important;
}}

</style>
""", unsafe_allow_html=True)


# Header
st.header("Hi! I'm YUVIX 👋")
st.subheader("How can I help you?")


# Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

if "role" not in st.session_state:

    role = st.chat_input(
        "First, enter your role for today's work"
    )

    if role:
        st.session_state.role = role

        st.session_state.messages = [
            {
                "role": "system",
                "content": role
            }
        ]

        st.rerun()

# Chat Section
else:

    # Display Previous Messages
    for message in st.session_state.messages:

        if message["role"] == "user":
            with st.chat_message("user"):
                st.write(message["content"])

        elif message["role"] == "assistant":
            with st.chat_message("assistant"):
                st.write(message["content"])

    question = st.chat_input("Ask anything.........")

    if question:

        question = " ".join(question.split())

        # Developer Information
        if "developed you" in question.lower():

            with st.chat_message("user"):
                st.write(question)

            with st.chat_message("assistant"):
                st.write(
                    "I was developed by Yuvraj Rathod "
                    "on 28/12/2026 using Python, "
                    "Streamlit, Groq, and Llama."
                )

            st.stop()

        if "your name" in question.lower():

            with st.chat_message("user"):
                st.write(question)

            with st.chat_message("assistant"):
                st.write("I'm YUVIX., HOW Can Help You ?")

            st.stop() 
        # Exit
        if question.lower() == "exit":
            st.session_state.clear()
            st.rerun()

        # Display User Message
        with st.chat_message("user"):
            st.write(question)

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        # AI Response
        with st.chat_message("assistant"):

            try:

                with st.spinner("YUVIX AI is thinking..."):

                    response = client.chat.completions.create(
                        model="openai/gpt-oss-120b",
                        messages=st.session_state.messages,
                        stream=True,
                        max_tokens=300
                    )

                    answer = ""
                    placeholder = st.empty()

                    for chunk in response:

                        if chunk.choices:
                            content = chunk.choices[0].delta.content

                            if content:
                                answer += content
                                placeholder.markdown(answer)

                    if answer:
                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer
                        })
                    else:
                        st.warning("No response received from AI.")

            except Exception as e:

                st.error(f"AI Error: {e}")
