// After deploying the backend, replace the second address with your Render backend URL.
window.API_URL = ["localhost", "127.0.0.1"].includes(location.hostname)
  ? "http://127.0.0.1:8000"
  : "https://mental-health-api-2x3c.onrender.com";
