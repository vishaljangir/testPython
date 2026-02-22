from rest_framework.viewsets import ModelViewSet
from django.shortcuts import render
from .models import User
from .serializers import UserSerializer
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated

# Create your views here.
def user_list(request):
    users = User.objects.all()
    return render(request, 'users/user_list.html', {'users': users})

class UserViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'])
    def adults(self, request):
        users = self.get_queryset().filter(age__gte=18)
        serializer = self.get_serializer(users, many=True)
        return Response(serializer.data)


    @action(detail=True, methods=['get'])
    def adult(self, request, pk=None):
        user = self.get_object()
        if user.age and user.age >= 18:
            serializer = self.get_serializer(user)
            return Response(serializer.data)
        else:
            return Response({'detail': 'User is not an adult.'}, status=400)

    @action(detail=False, methods=['post'])
    def create_adult(self, request):
        name = request.data.get('name')
        age = request.data.get('age')
    
        if age is not None and int(age) >= 18:
            user = User.objects.create(name=name, age=age)
            serializer = self.get_serializer(user)
            return Response(serializer.data, status=201)
        else:
            return Response({'detail': 'Age must be 18 or older to create an adult user.'}, status=400)
