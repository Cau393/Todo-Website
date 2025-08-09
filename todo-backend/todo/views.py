from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.http import Http404
from .models import Todo
from .serializers import TodoSerializer


class TodoListView(APIView):
    def get(self, request):
        """
        List all todos
        """
        # Get all objects
        todo = Todo.objects.all()
        
        # Serialize objects
        serializer = TodoSerializer(todo, many=True)
        
        # Return response with serialized data
        return Response(serializer.data)
    
    def post(self, request):
        """
        Create a new todo
        """
        # Get data from request
        data = request.data
        
        # Deserialize data
        serializer = TodoSerializer(data=data)
        
        # Checking if it is valid and then saving into DB
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        # Else return error with Bad Request because data was not valid
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class TodoDetailView(APIView):
    def get_object(self, pk):
        try:
            return Todo.objects.get(pk=pk)
        except Todo.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        """
        Get specific item
        """
        # Get the object
        todo = self.get_object(pk)

        # Serialize object
        serializer = TodoSerializer(todo)
        
        # Return response with serialized data
        return Response(serializer.data)
    
    def patch(self, request, pk):
        """
        Update a todo
        """
        # Get the object
        todo = self.get_object(pk)

        # Get data from request
        data = request.data

        # Deserialize data
        serializer = TodoSerializer(todo, data=data, partial=True)

        # Checking if it is valid and then saving into DB
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        # Else return error with Bad Request because data was not valid
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    
    def delete(self, request, pk):
        """
        Delete a todo
        """
        # Get the object
        todo = self.get_object(pk)

        # Delete object
        todo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

