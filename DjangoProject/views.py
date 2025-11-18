from rest_framework import viewsets
from .models import Note
from .serilizations import NoteSerializer

class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all()
    serializer_class = NoteSerializer