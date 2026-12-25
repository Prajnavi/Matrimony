from django.urls import path
from .views import *

urlpatterns = [
    path('send_intrest/<int:pk>', send_intrest, name="send_intrest"),
    path('received_intrests/',received_intrests, name="received_intrests"),
    path('respond_intrest/<int:pk>', respond_intrest, name="respond_intrest"),
    path('sent_intrests/', sent_intrests, name="sent_intrests"),
    path("block_user/<int:pk>", block_user, name="block_user"),
    path("unblock_user/<int:pk>", unblock_user, name="unblock_user"),
    path("blocked_users/", blocked_users, name="blocked_users"),
    path("report_profile/<int:pk>",report_profile,name='report_profile'),
    path("partner_preference/", partner_preference, name='partner_preference'),
    path("matches/",matches,name='matches')
]