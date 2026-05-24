/* Hydration and Client-Side JavaScript */

(function() {
    'use strict';

    console.log('Tvesa Dashboard - Client-side hydration initialized');

    // Configuration
    const config = {
        apiBase: '/api',
        wsUrl: `${window.location.protocol === 'https:' ? 'wss' : 'ws'}://${window.location.host}/ws`,
        tokenKey: 'tvesa_auth_token',
        userKey: 'tvesa_user',
    };

    // Token Management
    const tokenManager = {
        get() {
            return localStorage.getItem(config.tokenKey);
        },
        set(token) {
            localStorage.setItem(config.tokenKey, token);
        },
        clear() {
            localStorage.removeItem(config.tokenKey);
        },
        isValid() {
            const token = this.get();
            if (!token) return false;

            // Simple expiry check (in production, verify with backend)
            const user = JSON.parse(localStorage.getItem(config.userKey) || '{}');
            return user && user.id;
        }
    };

    // API Utilities
    const api = {
        async request(endpoint, options = {}) {
            const headers = {
                'Content-Type': 'application/json',
                ...options.headers,
            };

            const token = tokenManager.get();
            if (token) {
                headers['Authorization'] = `Bearer ${token}`;
            }

            const response = await fetch(`${config.apiBase}${endpoint}`, {
                ...options,
                headers,
            });

            if (!response.ok) {
                if (response.status === 401) {
                    tokenManager.clear();
                    window.location.href = '/login';
                }
                throw new Error(`API Error: ${response.status}`);
            }

            return response.json();
        },

        async get(endpoint) {
            return this.request(endpoint, { method: 'GET' });
        },

        async post(endpoint, data) {
            return this.request(endpoint, {
                method: 'POST',
                body: JSON.stringify(data),
            });
        },

        async put(endpoint, data) {
            return this.request(endpoint, {
                method: 'PUT',
                body: JSON.stringify(data),
            });
        },

        async delete(endpoint) {
            return this.request(endpoint, { method: 'DELETE' });
        },
    };

    // WebSocket Manager
    class WebSocketManager {
        constructor() {
            this.ws = null;
            this.reconnectAttempts = 0;
            this.maxReconnectAttempts = 5;
            this.heartbeatInterval = null;
        }

        connect() {
            if (this.ws) return;

            try {
                this.ws = new WebSocket(`${config.wsUrl}/notifications`);

                this.ws.onopen = () => {
                    console.log('WebSocket connected');
                    this.reconnectAttempts = 0;
                    this.startHeartbeat();
                };

                this.ws.onmessage = (event) => {
                    const message = JSON.parse(event.data);
                    this.handleMessage(message);
                };

                this.ws.onerror = (error) => {
                    console.error('WebSocket error:', error);
                };

                this.ws.onclose = () => {
                    console.log('WebSocket disconnected');
                    this.stopHeartbeat();
                    this.attemptReconnect();
                };
            } catch (error) {
                console.error('WebSocket connection failed:', error);
            }
        }

        disconnect() {
            if (this.ws) {
                this.ws.close();
                this.ws = null;
            }
            this.stopHeartbeat();
        }

        send(message) {
            if (this.ws && this.ws.readyState === WebSocket.OPEN) {
                this.ws.send(JSON.stringify(message));
            }
        }

        startHeartbeat() {
            this.heartbeatInterval = setInterval(() => {
                this.send({ type: 'heartbeat' });
            }, 30000);
        }

        stopHeartbeat() {
            if (this.heartbeatInterval) {
                clearInterval(this.heartbeatInterval);
                this.heartbeatInterval = null;
            }
        }

        attemptReconnect() {
            if (this.reconnectAttempts < this.maxReconnectAttempts) {
                this.reconnectAttempts++;
                const delay = Math.min(1000 * Math.pow(2, this.reconnectAttempts), 30000);
                console.log(`Reconnecting in ${delay}ms...`);
                setTimeout(() => this.connect(), delay);
            }
        }

        handleMessage(message) {
            const { type, message: msg } = message;

            switch (type) {
                case 'notification':
                    this.showNotification(msg);
                    break;
                case 'alert':
                    this.showAlert(msg);
                    break;
                case 'update':
                    this.handleUpdate(msg);
                    break;
                default:
                    console.log('Received message:', message);
            }
        }

        showNotification(message) {
            if ('Notification' in window && Notification.permission === 'granted') {
                new Notification('Tvesa Dashboard', { body: message });
            }
        }

        showAlert(message) {
            // Show in-app alert
            const alertDiv = document.createElement('div');
            alertDiv.className = 'notification-popup';
            alertDiv.textContent = message;
            document.body.appendChild(alertDiv);
            setTimeout(() => alertDiv.remove(), 5000);
        }

        handleUpdate(data) {
            console.log('Update received:', data);
            // Handle real-time updates here
        }
    }

    // Form Handling
    const forms = {
        init() {
            document.querySelectorAll('form').forEach(form => {
                form.addEventListener('submit', (e) => this.handleSubmit(e));
            });
        },

        async handleSubmit(event) {
            event.preventDefault();
            const form = event.target;
            const action = form.getAttribute('action');
            const method = (form.getAttribute('method') || 'POST').toUpperCase();
            const formData = new FormData(form);

            try {
                const data = Object.fromEntries(formData);
                const response = await api.request(action, {
                    method,
                    body: JSON.stringify(data),
                });

                if (response.success) {
                    console.log('Form submitted successfully:', response);
                    // Redirect or show success message
                } else {
                    console.error('Form submission failed:', response);
                }
            } catch (error) {
                console.error('Form submission error:', error);
            }
        }
    };

    // User Session Management
    const session = {
        async load() {
            if (!tokenManager.isValid()) {
                return;
            }

            try {
                const response = await api.get('/auth/me');
                if (response.success) {
                    localStorage.setItem(config.userKey, JSON.stringify(response.data));
                    this.updateUI(response.data);
                }
            } catch (error) {
                console.error('Failed to load session:', error);
            }
        },

        updateUI(user) {
            // Update UI with user information
            const userElements = document.querySelectorAll('[data-user-name]');
            userElements.forEach(el => {
                el.textContent = user.username;
            });
        },

        async logout() {
            try {
                await api.post('/auth/logout', {});
                tokenManager.clear();
                window.location.href = '/login';
            } catch (error) {
                console.error('Logout failed:', error);
            }
        }
    };

    // Initialize
    window.addEventListener('DOMContentLoaded', () => {
        console.log('Initializing Tvesa Dashboard');

        // Load session
        session.load();

        // Initialize forms
        forms.init();

        // Connect WebSocket
        const ws = new WebSocketManager();
        if (tokenManager.isValid()) {
            ws.connect();
        }

        // Store for global access
        window.tvesa = {
            api,
            session,
            tokenManager,
            ws,
        };
    });

    // Request notification permission
    if ('Notification' in window && Notification.permission === 'default') {
        Notification.requestPermission();
    }
})();
