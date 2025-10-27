from django.http import HttpResponse, JsonResponse
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import AnalyzedString
from .serializers import AnalyzedStringSerializer


# --- Home page ---
def home(request):
    return HttpResponse("""
        <html>
            <head>
                <title>String Analyzer API</title>
                <style>
                    body {
                        font-family: Arial, sans-serif;
                        text-align: center;
                        margin-top: 150px;
                        background-color: #f9fafb;
                        color: #333;
                    }
                    a {
                        color: #007bff;
                        text-decoration: none;
                        font-weight: bold;
                    }
                    a:hover {
                        text-decoration: underline;
                    }
                </style>
            </head>
            <body>
                <h1>Welcome to the String Analyzer API!</h1>
                <p><a href="/strings/">Click here</a> to explore the API.</p>
            </body>
        </html>
    """)


# --- List & Create ---
class StringListCreateView(generics.ListCreateAPIView):
    queryset = AnalyzedString.objects.all()
    serializer_class = AnalyzedStringSerializer


# --- Detail view ---
@api_view(['GET'])
def string_detail_view(request, text_value):
    try:
        analyzed = AnalyzedString.objects.get(text=text_value)
        serializer = AnalyzedStringSerializer(analyzed)
        return Response(serializer.data)
    except AnalyzedString.DoesNotExist:
        return Response({'error': 'String not found'}, status=status.HTTP_404_NOT_FOUND)


# --- Delete view ---
@api_view(['DELETE'])
def delete_string_view(request, text_value):
    try:
        analyzed = AnalyzedString.objects.get(text=text_value)
        analyzed.delete()
        return Response({'message': 'Deleted successfully'}, status=status.HTTP_200_OK)
    except AnalyzedString.DoesNotExist:
        return Response({'error': 'String not found'}, status=status.HTTP_404_NOT_FOUND)
