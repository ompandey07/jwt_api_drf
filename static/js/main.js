const API_BASE_URL = '/api';

function getAuthToken() {
    return localStorage.getItem('access_token');
}

function setAuthToken(token) {
    localStorage.setItem('access_token', token);
}

function getRefreshToken() {
    return localStorage.getItem('refresh_token');
}

function setRefreshToken(token) {
    localStorage.setItem('refresh_token', token);
}

function logout() {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    window.location.href = '/login/';
}

async function fetchWithAuth(url, options = {}) {
    let token = getAuthToken();
    let headers = {
        'Content-Type': 'application/json',
        ...options.headers
    };

    if (token && !headers['Authorization']) {
        headers['Authorization'] = `Bearer ${token}`;
    }

    let response = await fetch(url, { ...options, headers });

    if (response.status === 401) {
        const refresh = getRefreshToken();
        if (refresh) {
            const refreshRes = await fetch(`${API_BASE_URL}/token/refresh/`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ refresh })
            });

            if (refreshRes.ok) {
                const data = await refreshRes.json();
                setAuthToken(data.access);
                headers['Authorization'] = `Bearer ${data.access}`;
                response = await fetch(url, { ...options, headers });
            } else {
                logout();
            }
        } else {
            if (!url.includes('/login')) {
                 logout();
            }
        }
    }
    return response;
}
