from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from .models import Request
from .serializers import RequestSerializer

class RequestViewSet(viewsets.ModelViewSet):
    serializer_class = RequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role in ['admin', 'hr', 'manager']:
            return Request.objects.all()
        return Request.objects.filter(author=user)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user, status='pending')

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        req = self.get_object()
        req.status = 'approved'
        req.save()
        self.send_websocket_notification(req.author.id, f"Ваша заявка {req.id} утверждена.")
        return Response({'status': 'approved'})

    def send_websocket_notification(self, user_id, message):
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            f"user_{user_id}",
            {
                "type": "send_notification",
                "message": message
            }
        )
