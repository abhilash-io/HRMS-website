import api from "../../api/axios";

export const markAttendance = (data) => api.post("/attendance/", data);
export const fetchAttendance = (params) => api.get("/attendance/", { params });
export const fetchSummary = (id) => api.get(`/attendance/summary/${id}`);