// Leaflet.js Geolocation and Map Picker for PawConnect

function initRescueMap(defaultLat = 19.0760, defaultLng = 72.8777) {
    const mapEl = document.getElementById('rescue-map');
    if (!mapEl) return;

    const latInput = document.getElementById('latitude');
    const lngInput = document.getElementById('longitude');
    const addressInput = document.getElementById('location_address');
    const gpsBtn = document.getElementById('btn-get-gps');

    const map = L.map('rescue-map').setView([defaultLat, defaultLng], 13);

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
    }).addTo(map);

    let marker = L.marker([defaultLat, defaultLng], { draggable: true }).addTo(map);

    function updateInputs(lat, lng) {
        if (latInput) latInput.value = lat.toFixed(6);
        if (lngInput) lngInput.value = lng.toFixed(6);
    }

    marker.on('dragend', function (e) {
        const pos = e.target.getLatLng();
        updateInputs(pos.lat, pos.lng);
    });

    map.on('click', function (e) {
        marker.setLatLng(e.latlng);
        updateInputs(e.latlng.lat, e.latlng.lng);
    });

    if (gpsBtn) {
        gpsBtn.addEventListener('click', () => {
            gpsBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-1"></i> Detecting GPS...';
            if (navigator.geolocation) {
                navigator.geolocation.getCurrentPosition(
                    (position) => {
                        const lat = position.coords.latitude;
                        const lng = position.coords.longitude;
                        map.setView([lat, lng], 16);
                        marker.setLatLng([lat, lng]);
                        updateInputs(lat, lng);
                        gpsBtn.innerHTML = '<i class="fas fa-check-circle text-success me-1"></i> GPS Detected!';
                        setTimeout(() => {
                            gpsBtn.innerHTML = '<i class="fas fa-location-crosshairs me-1"></i> Auto-Detect My GPS';
                        }, 3000);
                    },
                    (error) => {
                        gpsBtn.innerHTML = '<i class="fas fa-exclamation-triangle text-danger me-1"></i> GPS Denied';
                        alert('Could not retrieve GPS location. Please drag the pin on the map to set your location.');
                    },
                    { enableHighAccuracy: true, timeout: 8000 }
                );
            }
        });
    }

    updateInputs(defaultLat, defaultLng);
}

function initSheltersMap(shelters) {
    const mapEl = document.getElementById('shelters-map');
    if (!mapEl || !shelters || !shelters.length) return;

    const map = L.map('shelters-map').setView([19.0760, 72.8777], 11);

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; OpenStreetMap contributors'
    }).addTo(map);

    shelters.forEach(s => {
        if (s.latitude && s.longitude) {
            const popupContent = `
                <div style="font-family: sans-serif; font-size: 13px;">
                    <strong style="color: #2563eb; font-size: 14px;">${s.name}</strong><br>
                    <i class="fas fa-map-marker-alt text-danger"></i> ${s.address}, ${s.city}<br>
                    <i class="fas fa-phone text-success"></i> ${s.phone}<br>
                    <i class="fas fa-envelope text-primary"></i> ${s.email}<br>
                    <div style="margin-top: 5px; font-weight: bold; color: #059669;">
                        Capacity: ${s.current_occupancy}/${s.capacity} pets
                    </div>
                </div>
            `;
            L.marker([s.latitude, s.longitude]).addTo(map).bindPopup(popupContent);
        }
    });
}
