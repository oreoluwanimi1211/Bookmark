from django.shortcuts import render, get_object_or_404
from .models import News, Bookmark
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import  APIView
from .serializers import NewsCreateSerializer, NewsDetailSerializer


def all_news(request):
    news = News.objects.all()
    return render(request, "news/home.html", {"news": news})


class CreateAPIView(APIView):
    def get(self, request):
        all_news = News.objects.all()
        serializer = NewsDetailSerializer(all_news, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
    def post(self, request):
        serializer = NewsCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    

class RetrieveAPIView(APIView):
    def get(self, request, slug):
        news = get_object_or_404(News, slug=slug)
        serializer = NewsDetailSerializer(news)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, slug):
        news = get_object_or_404(News, slug=slug)
        serializer = NewsDetailSerializer(news, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, slug):
        news = get_object_or_404(News, slug=slug)
        news.delete()
        return Response({"message": "movie deleted successfully"}, status=status.HTTP_204_NO_CONTENT)