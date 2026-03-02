import api from "../../api/axios";

export const fetchDashboard = () => api.get("/dashboard/summary");