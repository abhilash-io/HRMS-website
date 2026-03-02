import { useState } from "react";
import EmployeeForm from "../features/employee/EmployeeForm";
import EmployeeList from "../features/employee/EmployeeList";

export default function EmployeesPage() {
    const [refresh, setRefresh] = useState(false);

    return (
        <div className="max-w-6xl mx-auto p-6 grid md:grid-cols-2 gap-6">
            <EmployeeForm onSuccess={() => setRefresh(!refresh)} />
            <EmployeeList refresh={refresh} />
        </div>
    );
}