from rest_framework.views import APIView
from rest_framework.response import Response

class DemoAPI(APIView):
    def get(self, request):
        raise ValueError("Something went wrong!")  # force an error
