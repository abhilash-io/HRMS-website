import { useEffect, useState } from "react";
import { markAttendance, fetchAttendance } from "../features/attendance/attendance.api";
import Input from "../components/common/Input";
import Button from "../components/common/Button";
import Loader from "../components/common/Loader";

export default function AttendancePage() {
    const [form, setForm] = useState({ employee_code: "", date: "", status: "Present" });
    const [records, setRecords] = useState([]);
    const [loading, setLoading] = useState(true);

    const loadData = async () => {
        const res = await fetchAttendance();
        setRecords(res.data);
        setLoading(false);
    };

    useEffect(() => {
        loadData();
    }, []);

    const submit = async (e) => {
        e.preventDefault();
        await markAttendance(form);
        loadData();
    };

    if (loading) return <Loader />;

    return (
        <div className="max-w-5xl mx-auto p-6 space-y-6">
            <form onSubmit={submit} className="bg-white p-6 shadow rounded-xl">
                <h2 className="text-lg font-semibold mb-4">Mark Attendance</h2>

                <Input
                    label="Employee Code"
                    value={form.employee_code}
                    onChange={(e) =>
                        setForm({ ...form, employee_code: e.target.value })
                    }
                />
                <Input type="date" label="Date"
                    onChange={(e) => setForm({ ...form, date: e.target.value })}
                />

                <select
                    className="border px-3 py-2 rounded-lg mb-4"
                    onChange={(e) => setForm({ ...form, status: e.target.value })}
                >
                    <option>Present</option>
                    <option>Absent</option>
                </select>

                <Button type="submit">Mark Attendance</Button>
            </form>

            <div className="bg-white shadow rounded-xl p-6">
                <h2 className="font-semibold mb-4">Attendance Records</h2>
                {records.map((rec) => (
                    <div key={rec.id} className="border-b py-2">
                        {rec.employee.full_name} - {rec.date} - {rec.status}
                    </div>
                ))}
            </div>
        </div>
    );
}