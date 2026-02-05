from django.http import JsonResponse
from django.core.cache import cache
from django.utils.deprecation import MiddlewareMixin
from django.conf import settings
import time


class RateLimitMiddleware(MiddlewareMixin):
    """Rate limiting middleware for submit endpoints"""
    
    RATE_LIMITS = {
        'submit_exercise': {'requests': 10, 'window': 60},  # 10 requests per minute
        'submit_quiz': {'requests': 5, 'window': 300},      # 5 quizzes per 5 minutes
        'mark_complete': {'requests': 30, 'window': 60},     # 30 per minute
        'default': {'requests': 60, 'window': 60},           # 60 per minute
    }
    
    def get_client_ip(self, request):
        """Get client IP from request"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            return x_forwarded_for.split(',')[0].strip()
        return request.META.get('REMOTE_ADDR', 'unknown')
    
    def get_rate_limit_key(self, request, endpoint_type):
        """Generate rate limit cache key"""
        ip = self.get_client_ip(request)
        user_id = request.user.id if request.user.is_authenticated else 'anonymous'
        return f'rate_limit:{endpoint_type}:{ip}:{user_id}'
    
    def is_rate_limited(self, request, endpoint_type):
        """Check if request is rate limited"""
        rate_config = self.RATE_LIMITS.get(endpoint_type, self.RATE_LIMITS['default'])
        cache_key = self.get_rate_limit_key(request, endpoint_type)
        
        current_time = int(time.time())
        window_start = current_time - rate_config['window']
        
        # Get existing requests
        requests = cache.get(cache_key, [])
        requests = [t for t in requests if t > window_start]
        
        # Check limit
        if len(requests) >= rate_config['requests']:
            return True
        
        # Add current request
        requests.append(current_time)
        cache.set(cache_key, requests, rate_config['window'])
        
        return False
    
    def process_view(self, request, view_func, view_args, view_kwargs):
        """Process view and check rate limits"""
        # Skip for safe methods
        if request.method in ['GET', 'HEAD', 'OPTIONS']:
            return None
        
        # Check specific endpoints
        path = request.path
        
        if 'submit_exercise' in path:
            if self.is_rate_limited(request, 'submit_exercise'):
                return JsonResponse({
                    'error': 'Rate limit exceeded. Please wait before submitting again.'
                }, status=429)
        
        elif 'submit' in path and 'quiz' in path:
            if self.is_rate_limited(request, 'submit_quiz'):
                return JsonResponse({
                    'error': 'Rate limit exceeded for quiz submissions.'
                }, status=429)
        
        elif 'mark_complete' in path:
            if self.is_rate_limited(request, 'mark_complete'):
                return JsonResponse({
                    'error': 'Rate limit exceeded.'
                }, status=429)
        
        return None


class SecurityHeadersMiddleware(MiddlewareMixin):
    """Add security headers to responses"""
    
    SECURITY_HEADERS = {
        'X-Content-Type-Options': 'nosniff',
        'X-Frame-Options': 'DENY',
        'X-XSS-Protection': '1; mode=block',
        'Referrer-Policy': 'strict-origin-when-cross-origin',
        'Permissions-Policy': 'geolocation=(), microphone=(), camera=()',
    }
    
    def process_response(self, request, response):
        """Add security headers to response"""
        # Don't add headers to error responses
        if response.status_code >= 400:
            return response
        
        # Add headers
        for header, value in self.SECURITY_HEADERS.items():
            if header not in response:
                response[header] = value
        
        # Add CSP header for production
        if not settings.DEBUG:
            response['Content-Security-Policy'] = (
                "default-src 'self'; "
                "style-src 'self' 'unsafe-inline'; "
                "script-src 'self' 'unsafe-inline'; "
                "img-src 'self' data:; "
                "font-src 'self';"
            )
        
        return response
