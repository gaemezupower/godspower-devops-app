import platform
import os
import socket
import datetime
import json
import psutil
import shutil
from django.http import JsonResponse
from django.shortcuts import render


def index(request):
    """Main dashboard page."""
    return render(request, 'index.html')


def health(request):
    """Health check endpoint - standard for K8s liveness/readiness probes."""
    return JsonResponse({
        'status': 'healthy',
        'timestamp': datetime.datetime.utcnow().isoformat() + 'Z',
        'service': 'godspower-devops-app',
        'version': os.environ.get('APP_VERSION', '1.0.0'),
    })


def metrics(request):
    """Prometheus-style metrics endpoint."""
    cpu_percent = psutil.cpu_percent(interval=0.1)
    memory = psutil.virtual_memory()
    disk = shutil.disk_usage('/')

    metrics_text = f"""# HELP app_cpu_usage_percent Current CPU usage percentage
# TYPE app_cpu_usage_percent gauge
app_cpu_usage_percent {cpu_percent}

# HELP app_memory_usage_bytes Current memory usage in bytes
# TYPE app_memory_usage_bytes gauge
app_memory_usage_bytes {memory.used}

# HELP app_memory_total_bytes Total memory in bytes
# TYPE app_memory_total_bytes gauge
app_memory_total_bytes {memory.total}

# HELP app_memory_usage_percent Memory usage percentage
# TYPE app_memory_usage_percent gauge
app_memory_usage_percent {memory.percent}

# HELP app_disk_usage_bytes Disk usage in bytes
# TYPE app_disk_usage_bytes gauge
app_disk_usage_bytes {disk.used}

# HELP app_disk_total_bytes Total disk in bytes
# TYPE app_disk_total_bytes gauge
app_disk_total_bytes {disk.total}

# HELP app_uptime_seconds Application uptime
# TYPE app_uptime_seconds gauge
app_uptime_seconds {psutil.boot_time()}

# HELP app_info Application information
# TYPE app_info gauge
app_info{{version="{os.environ.get('APP_VERSION', '1.0.0')}",python="{platform.python_version()}"}} 1
"""
    from django.http import HttpResponse
    return HttpResponse(metrics_text, content_type='text/plain; charset=utf-8')


def sysinfo(request):
    """System information API - shows container/host details."""
    cpu_percent = psutil.cpu_percent(interval=0.1)
    memory = psutil.virtual_memory()
    disk = shutil.disk_usage('/')

    # Detect if running in Docker
    in_docker = os.path.exists('/.dockerenv') or os.path.exists('/run/.containerenv')

    # Get environment info
    env_vars = {
        'APP_VERSION': os.environ.get('APP_VERSION', '1.0.0'),
        'DJANGO_DEBUG': os.environ.get('DJANGO_DEBUG', 'True'),
        'HOSTNAME': os.environ.get('HOSTNAME', socket.gethostname()),
        'ENVIRONMENT': os.environ.get('ENVIRONMENT', 'development'),
    }

    return JsonResponse({
        'hostname': socket.gethostname(),
        'platform': platform.system(),
        'platform_version': platform.version(),
        'architecture': platform.machine(),
        'python_version': platform.python_version(),
        'processor': platform.processor() or 'N/A',
        'container': {
            'is_containerized': in_docker,
            'runtime': 'Docker' if in_docker else 'Native',
            'container_id': socket.gethostname() if in_docker else 'N/A',
        },
        'cpu': {
            'cores': psutil.cpu_count(logical=False) or 1,
            'threads': psutil.cpu_count(logical=True) or 1,
            'usage_percent': cpu_percent,
        },
        'memory': {
            'total_gb': round(memory.total / (1024**3), 2),
            'used_gb': round(memory.used / (1024**3), 2),
            'available_gb': round(memory.available / (1024**3), 2),
            'usage_percent': memory.percent,
        },
        'disk': {
            'total_gb': round(disk.total / (1024**3), 2),
            'used_gb': round(disk.used / (1024**3), 2),
            'free_gb': round(disk.free / (1024**3), 2),
            'usage_percent': round(disk.used / disk.total * 100, 1),
        },
        'network': {
            'hostname': socket.gethostname(),
            'fqdn': socket.getfqdn(),
        },
        'environment': env_vars,
        'timestamp': datetime.datetime.utcnow().isoformat() + 'Z',
    })


def config(request):
    """Configuration endpoint - shows non-sensitive app config."""
    return JsonResponse({
        'app_name': "Godspower's DevOps & Cloud Class App",
        'version': os.environ.get('APP_VERSION', '1.0.0'),
        'environment': os.environ.get('ENVIRONMENT', 'development'),
        'debug': os.environ.get('DJANGO_DEBUG', 'True'),
        'features': {
            'health_check': '/api/health/',
            'metrics': '/api/metrics/',
            'system_info': '/api/sysinfo/',
            'config': '/api/config/',
        },
        'devops_stack': {
            'containerization': 'Docker',
            'orchestration': 'Kubernetes-ready',
            'ci_cd': 'GitHub Actions',
            'monitoring': 'Prometheus metrics',
            'web_server': 'Gunicorn + WhiteNoise',
            'framework': f'Django {__import__("django").get_version()}',
            'language': f'Python {platform.python_version()}',
        }
    })
