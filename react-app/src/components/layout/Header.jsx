import { Link, useLocation } from "react-router-dom";

export default function Header() {
    const { pathname } = useLocation();

    const linkClass = (path) =>
        `px-3 py-2 rounded-lg ${pathname === path ? "bg-white text-blue-600" : "text-white hover:bg-blue-700"
        }`;

    return (
        <header className="bg-blue-600 shadow">
            <div className="max-w-6xl mx-auto flex justify-between items-center p-4">
                <h1 className="text-white text-xl font-bold">HRMS Lite</h1>
                <nav className="flex gap-3">
                    <Link to="/" className={linkClass("/")}>Dashboard</Link>
                    <Link to="/employees" className={linkClass("/employees")}>Employees</Link>
                    <Link to="/attendance" className={linkClass("/attendance")}>Attendance</Link>
                </nav>
            </div>
        </header>
    );
}