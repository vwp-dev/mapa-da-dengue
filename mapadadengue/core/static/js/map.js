
function mapPrepare() {
    const map = L.map('map').setView([-27.017654168011667, -48.65525212434512], 14); 
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);
    
    fetch('/api/pontos/')
        .then(response => response.json())
        .then(spots => {
            spots.forEach(spot => {
                let color;

                if (spot.type === '1') {
                    color = 'var(--color-type-focus)';

                } else if (spot.type === '2') {
                    color = 'var(--color-type-suspected-case)';

                } else if (spot.type === '3') {
                    color = 'var(--color-type-confirmed-case)';
                } else {
                    color = '#FFFFFF'
                }
                
                const marker = L.circleMarker([spot.lat, spot.lng], {
                    color: color,
                    fillColor: color,
                    radius: 10,
                    fillOpacity: 0.8
                }).addTo(map);

                marker.bindPopup(`${spot.title}<br>${spot.description}`);
            });
        });
}

document.addEventListener("DOMContentLoaded", function() {
    mapPrepare();
})