import axios from 'axios';

// Set to true to use mock data instead of real backend during development
export const USE_MOCK = false;

const apiClient = axios.create({
    baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
    headers: {
        'Content-Type': 'application/json'
    }
});

export default apiClient;
