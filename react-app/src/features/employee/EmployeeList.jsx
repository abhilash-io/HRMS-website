import { useEffect, useState } from "react";
import { fetchEmployees, deleteEmployee, restoreEmployee } from "./employee.api";
import Loader from "../../components/common/Loader";
import Button from "../../components/common/Button";

export default function EmployeeList({ refresh }) {
    const [employees, setEmployees] = useState([]);
    const [loading, setLoading] = useState(true);

    const loadEmployees = async () => {
        setLoading(true);
        const res = await fetchEmployees();
        setEmployees(res.data);
        setLoading(false);
    };

    useEffect(() => {
        loadEmployees();
    }, [refresh]);

    if (loading) return <Loader />;

    return (
        <div className="bg-white shadow rounded-xl p-6">
            <h2 className="text-lg font-semibold mb-4">Employee List</h2>

            <div className="grid md:grid-cols-2 gap-4">
                {employees.map((emp) => (
                    <div
                        key={emp.id}
                        className="border rounded-lg p-4 flex justify-between items-center"
                    >
                        <div>
                            <p className="font-semibold">{emp.full_name}</p>
                            <p className="text-sm text-gray-500">{emp.email}</p>
                            <p className="text-xs">{emp.department}</p>
                            {emp.is_deleted && (
                                <span className="text-red-500 text-xs">(Deleted)</span>
                            )}
                        </div>

                        {emp.is_deleted ? (
                            <Button onClick={() => restoreEmployee(emp.id).then(loadEmployees)}>
                                Restore
                            </Button>
                        ) : (
                            <Button
                                className="bg-red-500 hover:bg-red-600"
                                onClick={() => deleteEmployee(emp.id).then(loadEmployees)}
                            >
                                Delete
                            </Button>
                        )}
                    </div>
                ))}
            </div>
        </div>
    );
}