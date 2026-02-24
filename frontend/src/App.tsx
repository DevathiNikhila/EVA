import './App.css'
import Chat from './components/Chat'

function App() {
  return (
    <div className="app">
      <h1>EVA</h1>
      <p style={{ margin: '0 0 1rem', color: '#666', fontSize: '0.95rem' }}>
        Your everyday AI assistant
      </p>
      <div className="chat-wrapper">
        <Chat />
      </div>
    </div>
  )
}

export default App
