from django.shortcuts import render
from .models import images,Conversation,Message
from django.http import JsonResponse
from chatbot.chat_bot.medical_chatbot import ChatResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

def index(request):
    im=images.objects.filter(name='avatar')
    h={'avatar':im}
    return render(request,'chatbot/index.html',h)

class BotResponse(APIView):
    def get(self,request):
        query=request.GET.get('message')
        con_id = request.GET.get("con_id",None)
        if not con_id:
            conversation = Conversation.objects.create()
        else:
            conversation = Conversation.objects.get(id = con_id)
        query=query.lower()
        try:
            bot = ChatResponse()
            hist = bot.get_con_hist(conversation)
            clf_resp = bot.classify(query=query, conv_hist=hist)
            message = Message.objects.create(
                message_text = query,
                classification = clf_resp,
                conversation = conversation
            )
            bot_response=bot.chatbot_reply(query=query, conv_hist=hist, clf_resp=clf_resp)
            message = Message.objects.create(
                message_text = query,
                classification = clf_resp,
                conversation = conversation,
                sender = "Bot"
            )
            return Response(
                    {
                        'message':bot_response,
                        'conversation_id':conversation.id
                    },status=status.HTTP_200_OK
                )
        except Exception as e:
            bot_response=''
            print(e)
            return Response(
                {
                    "message":bot_response
                },status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )       
        

