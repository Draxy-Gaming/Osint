import React, { useState, useEffect } from 'react';
import Map, { Marker, NavigationControl } from 'react-map-gl';
import maplibregl from 'maplibre-gl';
import 'maplibre-gl/dist/maplibre-gl.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function MapComponent() {
  const [events, setEvents] = useState([]);

  useEffect(() => {
    // Fetch initial events
    fetch(`${API_URL}/events`)
      .then(res => res.json())
      .then(data => setEvents(data))
      .catch(err => console.error("Error fetching events:", err));
  }, []);

  return (
    <Map
      initialViewState={{
        longitude: 90.3563, // Bangladesh center
        latitude: 23.6850,
        zoom: 6
      }}
      style={{ width: '100%', height: '100%' }}
      mapStyle="https://basemaps.cartocdn.com/gl/positron-gl-style/style.json"
      mapLib={maplibregl}
    >
      <NavigationControl position="top-right" />

      {events.map((event, index) => (
        event.location ? (
          <Marker
            key={event.id || index}
            longitude={event.location.lon}
            latitude={event.location.lat}
            color={event.source === 'ACLED' ? 'red' : 'blue'}
          />
        ) : null
      ))}
    </Map>
  );
}

export default MapComponent;