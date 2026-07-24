import axios from "axios";

const BASE_URL = import.meta.env.VITE_API_URL;

console.log("==================================");
console.log("API BASE URL:", BASE_URL);
console.log("==================================");

const api = axios.create({
  baseURL: BASE_URL,
  timeout: 10000,
});

api.interceptors.request.use((config) => {
  console.log("➡️ Request URL:", `${config.baseURL}${config.url}`);
  return config;
});

api.interceptors.response.use(
  (response) => {
    console.log("✅ Response:", response.data);
    return response;
  },
  (error) => {
    console.error("❌ API Error:", error);
    return Promise.reject(error);
  }
);

export default api;