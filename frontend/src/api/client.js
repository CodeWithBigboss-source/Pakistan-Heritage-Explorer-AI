import axios from "axios";

const apiClient = axios.create({
  baseURL: "http://localhost:8000/api",
  timeout: 180000, // 3 minutes - generous for CPU-only LLM inference, will tune down later
});

export default apiClient;