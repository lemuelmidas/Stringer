from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.http import HttpResponse
from .models import AnalyzedString
from .serializers import AnalyzedStringSerializer
from .utils import analyze_string

class StringListCreateView(generics.ListCreateAPIView):
    queryset = AnalyzedString.objects.all()
    serializer_class = AnalyzedStringSerializer

@api_view(['GET'])
def string_detail_view(request, value):
    """
    Retrieve a single analyzed string by its value.
    """
    try:
        analyzed = AnalyzedString.objects.get(value=value)
        serializer = AnalyzedStringSerializer(analyzed)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except AnalyzedString.DoesNotExist:
        return Response({'error': 'String not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
def delete_analyzed_string(request, value):
    """
    Delete an analyzed string by its value.
    """
    try:
        analyzed = AnalyzedString.objects.get(value=value)
        analyzed.delete()
        return Response({'message': 'Deleted successfully'}, status=status.HTTP_200_OK)
    except AnalyzedString.DoesNotExist:
        return Response({'error': 'String not found'}, status=status.HTTP_404_NOT_FOUND)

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
