from .utils import URLShortenerUtils
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from django.http import HttpResponseRedirect


class URLShortenerView(APIView):
    def post(self, request: Request):
        original_url = request.data.get("original_url")
        if original_url and not original_url.startswith(("http://", "https://")):
            original_url = f"https://{original_url}"
        shortened_url = URLShortenerUtils.shorten_url(original_url)
        return Response({"shortened_url": shortened_url}, status=201)


class RetrieveShortenerView(APIView):
    def get(self, request: Request, short_code: str):
        original_url = URLShortenerUtils.get_original_url(short_code)
        print(f"Original URL: {original_url}")
        if original_url:
            return HttpResponseRedirect(redirect_to=original_url)
        return Response({"error": short_code}, status=404)