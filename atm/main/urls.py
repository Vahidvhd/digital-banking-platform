from django.urls import path
from . import views

urlpatterns = [
    path("", views.home_view, name="home"),
    path("signup/", views.signup_view, name="signup"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("account-card/", views.account_card_view, name="account_card"),
    path("deposit/", views.deposit_view, name="deposit"),
    path("withdraw/", views.withdraw_view, name="withdraw"),
    path("transfer/", views.transfer_view, name="transfer"),
    path("transaction-history/", views.transaction_history_view, name="transaction_history"),
    path("chatbot-api/", views.chatbot_api, name="chatbot_api"),
    path("crypto-prices/", views.crypto_prices_api, name="crypto_prices_api"),
]