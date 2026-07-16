import axios from "axios";

const api = axios.create({
  baseURL: "https://expense-tracker-smart-insighter-1.onrender.com"
});

export default api;