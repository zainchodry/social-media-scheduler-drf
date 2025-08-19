from celery import shared_task
from django.utils import timezone
from .models import Post

@shared_task
def publish_scheduled_posts():
    now = timezone.now()
    posts = Post.objects.filter(status='SCHEDULED', scheduled_time__lte=now)
    for post in posts:
        try:
            
            post.status = 'PUBLISHED'
            post.save()
        except Exception as e:
            post.status = 'FAILED'
            post.save()
