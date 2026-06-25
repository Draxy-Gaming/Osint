import React from 'react';
import MapComponent from './components/Map';
import FeedComponent from './components/Feed';
import './App.css'; // Just keeping it generic

function App() {
  return (
    <div style={{ display: 'flex', height: '100vh', width: '100vw' }}>
      <div style={{ flex: 1, position: 'relative' }}>
        <MapComponent />
      </div>
      <div style={{ width: '400px', backgroundColor: '#f5f5f5', borderLeft: '1px solid #ccc', overflowY: 'auto' }}>
        <FeedComponent />
      </div>
    </div>
  );
}

export default App;