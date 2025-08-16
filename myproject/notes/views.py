from rest_framework import viewsets, permissions
from .models import Note
from .serializers import NoteSerializer

class NoteViewSet(viewsets.ModelViewSet):
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # display notes of user onlyyyy
        return Note.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        # save note and connect it with current user
        serializer.save(owner=self.request.user)
