// Main JS for global interactions
const CacheManager = {
    set: (key, data) => {
        const item = {
            data: data,
            expiry: Date.now() + (1000 * 60 * 30), // 30 mins
        };
        localStorage.setItem(key, JSON.stringify(item));
    },
    get: (key) => {
        const itemStr = localStorage.getItem(key);
        if (!itemStr) return null;
        const item = JSON.parse(itemStr);
        if (Date.now() > item.expiry) {
            localStorage.removeItem(key);
            return null;
        }
        return item.data;
    }
};

document.addEventListener('DOMContentLoaded', () => {
    console.log("Apothecary Core Initialized");
});
