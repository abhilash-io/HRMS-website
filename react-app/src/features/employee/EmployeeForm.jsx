import { useState } from "react";
import Input from "../../components/common/Input";
import Button from "../../components/common/Button";
import { createEmployee } from "./employee.api";

export default function EmployeeForm({ onSuccess }) {
    const [form, setForm] = useState({
        employee_code: "",
        full_name: "",
        email: "",
        department: "",
    });

    const [loading, setLoading] = useState(false);

    const handleChange = (key, value) => {
        setForm({ ...form, [key]: value });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        try {
            setLoading(true);
            await createEmployee(form);
            setForm({ employee_code: "", full_name: "", email: "", department: "" });
            onSuccess();
        } catch (err) {
            alert(err.response?.data?.detail || "Error creating employee");
        } finally {
            setLoading(false);
        }
    };

    return (
        <form
            onSubmit={handleSubmit}
            className="bg-white shadow p-6 rounded-xl"
        >
            <h2 className="text-lg font-semibold mb-4">Add Employee</h2>

            <Input label="Employee Code"
                value={form.employee_code}
                onChange={(e) => handleChange("employee_code", e.target.value)}
            />
            <Input label="Full Name"
                value={form.full_name}
                onChange={(e) => handleChange("full_name", e.target.value)}
            />
            <Input label="Email"
                value={form.email}
                onChange={(e) => handleChange("email", e.target.value)}
            />
            <Input label="Department"
                value={form.department}
                onChange={(e) => handleChange("department", e.target.value)}
            />

            <Button type="submit" className="w-full mt-2">
                {loading ? "Saving..." : "Add Employee"}
            </Button>
        </form>
    );
}