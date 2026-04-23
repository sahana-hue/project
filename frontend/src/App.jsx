import React from 'react'
import DiseaseDetector from './components/DiseaseDetector'
import './index.css'

function App() {
  return (
    <div className="App">
      <DiseaseDetector />
      <footer style={{ marginTop: '2rem', textAlign: 'center', color: '#64748b', fontSize: '0.9rem' }}>
        Built with ❤️ using TensorFlow & React
      </footer>
    </div>
  )
}

export default App
