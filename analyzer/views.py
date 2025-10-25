from rest_framework import generics
from .models import AnalyzedString
from .serializers import AnalyzedStringSerializer

class StringListCreateView(generics.ListCreateAPIView):
    queryset = AnalyzedString.objects.all()
    serializer_class = AnalyzedStringSerializer



from django.http import JsonResponse

from django.http import HttpResponse

def home(request):
    """
    Simple homepage for the String Analyzer API.
    """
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
