from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from ratelimit.decorators import ratelimit


@require_POST
@ratelimit(key='ip', rate='5/m', method='POST', block=True)
def login_view(request):
    """
    Rate-limited login view.
    Anonymous users: 5 requests per minute
    """
    return JsonResponse({"message": "Login attempt received"})


@require_POST
@login_required
@ratelimit(key='ip', rate='10/m', method='POST', block=True)
def authenticated_sensitive_view(request):
    """
    Rate-limited view for authenticated users.
    Authenticated users: 10 requests per minute
    """
    return JsonResponse({"message": "Authenticated request received"})
