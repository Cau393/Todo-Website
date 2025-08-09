from unittest import TestCase
from rest_framework.test import APIRequestFactory
from todo import views
from todo.models import Todo

def creating_todo():
    return Todo.objects.create(title='Test todo', completed=False)

def deleting_todo(todo):
    return Todo.objects.get(pk=todo.pk).delete()

class TodoViewTests(TestCase):
    def test_post_todo(self):
        """
        Test that a POST request to /api/todo-list/ creates a new todo item.
        """
        # Creating a POST request to /api/todo-list/
        factory = APIRequestFactory()
        request = factory.post('/api/todo-list/', {"title": "Test todo"}, format='json')
        response = views.TodoListView.as_view()(request)
        
        # Add cleanup for the recently created todo
        created_todo = Todo.objects.get(title="Test todo")
        self.addCleanup(deleting_todo, created_todo)

        # Checking if the response status code is 201 (Created)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['title'], 'Test todo')
    
    def test_get_todo(self):
        """
        Test that a GET request to /api/todo-list/ returns a list of all todo items.
        """
        # Creating and deleting instance of Todo Model
        todo = creating_todo()
        self.addCleanup(deleting_todo, todo)

        # Checking if I can get a list of all todo items
        factory = APIRequestFactory()
        request = factory.get('/api/todo-list/')
        response = views.TodoListView.as_view()(request)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], 'Test todo')

class TodoDetailTest(TestCase):
    def setUp(self):
        self.todo = creating_todo()
    
    def tearDown(self):
        # This runs even if assertions fail
        if hasattr(self, 'todo'):
            deleting_todo(self.todo)
    
    def test_get_todo(self):
        """
        Test that a GET request to /api/todo-detail/<pk>/ returns the todo item with the given primary key.
        """
        factory = APIRequestFactory()
        request = factory.get(f'/api/todo-detail/{self.todo.pk}/')
        response = views.TodoDetailView.as_view()(request, pk=self.todo.pk)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['title'], 'Test todo')
    
    def test_patch_todo(self):
        """
        Test that a PATCH request to /api/todo-detail/<pk>/ updates the todo item with the given primary key.
        """
        factory = APIRequestFactory()
        request = factory.patch(f'/api/todo-detail/{self.todo.pk}/', {"title": "Updated todo"}, format='json')
        response = views.TodoDetailView.as_view()(request, pk=self.todo.pk)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['title'], 'Updated todo')
    
    def test_delete_todo(self):
        """
        Test that a DELETE request to /api/todo-detail/<pk>/ deletes the todo item with the given primary key.
        """
        factory = APIRequestFactory()
        request = factory.delete(f'/api/todo-detail/{self.todo.pk}/')
        response = views.TodoDetailView.as_view()(request, pk=self.todo.pk)
        self.assertEqual(response.status_code, 204)
        
        self.tearDown = lambda: None
    
