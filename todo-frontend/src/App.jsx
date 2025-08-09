import TodoList from './components/TodoList';
import Footer from './components/Footer';


const App = () => {
  return (
    <>
      <header key="header">
          <h1>Todo List Page</h1>
      </header>,
      <main key="main">
        <TodoList />
      </main>,
      <Footer key="footer" />
    </>
  );
}

export default App;