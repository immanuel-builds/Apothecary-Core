/**
 * Apothecary Core - Offline Smart Cache Mode
 * Wraps local storage for intelligent caching of static data (like substances list)
 * and recent interactions to improve performance and allow limited offline access.
 */

const SmartCache = {
    _prefix: 'apothecary_core_',
    _expiry: 1000 * 60 * 60 * 24, // 24 hours

    set: function(key, data) {
        const payload = {
            timestamp: Date.now(),
            data: data
        };
        try {
            localStorage.setItem(this._prefix + key, JSON.stringify(payload));
        } catch (e) {
            console.warn("SmartCache set failed, possibly quota exceeded", e);
            // Clear old cache to free space
            this.clearAll();
        }
    },

    get: function(key) {
        try {
            const stored = localStorage.getItem(this._prefix + key);
            if (!stored) return null;
            
            const payload = JSON.parse(stored);
            if (Date.now() - payload.timestamp > this._expiry) {
                this.remove(key);
                return null;
            }
            return payload.data;
        } catch (e) {
            console.error("SmartCache parse error", e);
            return null;
        }
    },

    remove: function(key) {
        localStorage.removeItem(this._prefix + key);
    },

    clearAll: function() {
        for (let i = 0; i < localStorage.length; i++) {
            const key = localStorage.key(i);
            if (key && key.startsWith(this._prefix)) {
                localStorage.removeItem(key);
            }
        }
    },

    /**
     * Intelligent Fetch Wrapper
     * Usage: SmartCache.fetch('/api/substances', { cacheFirst: true })
     */
    fetch: async function(url, options = {}, cacheOptions = { cacheFirst: true, cacheTime: this._expiry }) {
        const cacheKey = btoa(url + JSON.stringify(options.body || {})); // simple hash
        
        if (cacheOptions.cacheFirst && options.method !== 'POST') {
            const cached = this.get(cacheKey);
            if (cached) {
                console.log(`[SmartCache] Hit for ${url}`);
                // Return a mocked Response-like object
                return {
                    ok: true,
                    json: async () => cached
                };
            }
        }

        try {
            const response = await fetch(url, options);
            if (response.ok && options.method !== 'POST') {
                // Clone response so we can read json and still return original
                const clone = response.clone();
                const data = await clone.json();
                this.set(cacheKey, data);
            }
            return response;
        } catch (error) {
            // If network fails (offline), try to serve stale cache
            console.warn(`[SmartCache] Network failed for ${url}, attempting stale cache rescue.`);
            const stale = this.get(cacheKey);
            if (stale) {
                return {
                    ok: true,
                    json: async () => stale
                };
            }
            throw error; // Let the caller handle true failure
        }
    }
};

window.SmartCache = SmartCache;
