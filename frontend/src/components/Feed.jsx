import React, { useState, useEffect } from 'react';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function FeedComponent() {
  const [events, setEvents] = useState([]);

  useEffect(() => {
    // 1. Fetch historical events
    fetch(`${API_URL}/events`)
      .then(res => res.json())
      .then(data => setEvents(data))
      .catch(err => console.error("Error fetching events:", err));

    // 2. Connect WebSocket for live events
    const wsUrl = API_URL.replace('http', 'ws');
    const ws = new WebSocket(`${wsUrl}/live`);

    ws.onmessage = (event) => {
      const newEvent = JSON.parse(event.data);
      setEvents(prev => [newEvent, ...prev]);
    };

    return () => {
      ws.close();
    };
  }, []);

  return (
    <div style={{ padding: '10px' }}>
      <h2>Live Feed</h2>
      {events.length === 0 ? <p>No events yet.</p> : null}

      {events.map((evt, idx) => (
        <div key={evt.id || idx} style={{
          backgroundColor: 'white',
          padding: '10px',
          marginBottom: '10px',
          borderRadius: '5px',
          boxShadow: '0 1px 3px rgba(0,0,0,0.1)'
        }}>
          <div style={{ fontSize: '12px', color: '#666', marginBottom: '5px' }}>
            <strong>{evt.source}</strong> • {new Date(evt.timestamp).toLocaleTimeString()}
          </div>
          <div style={{ fontWeight: 'bold', marginBottom: '5px' }}>
            {evt.title}
          </div>
          {evt.body && (
            <div style={{ fontSize: '14px', color: '#444' }}>
              {evt.body}
            </div>
          )}
          {evt.categories && evt.categories.length > 0 && (
            <div style={{ marginTop: '5px' }}>
              {evt.categories.map(c => (
                <span key={c} style={{
                  display: 'inline-block',
                  backgroundColor: '#eee',
                  padding: '2px 6px',
                  borderRadius: '10px',
                  fontSize: '10px',
                  marginRight: '4px'
                }}>{c}</span>
              ))}
            </div>
          )}
        </div>
      ))}
    </div>
  );
}

export default FeedComponent;