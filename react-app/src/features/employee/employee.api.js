import api from "../../api/axios";

export const fetchEmployees = () => api.get("/employees/");
export const createEmployee = (data) => api.post("/employees/", data);
export const deleteEmployee = (id) => api.delete(`/employees/${id}`);
export const restoreEmployee = (id) => api.post(`/employees/restore/${id}`);