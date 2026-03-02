import { useEffect, useState } from "react";
import api from "../api/axios";
import Loader from "../components/common/Loader";

export default function DashboardPage() {
    const [data, setData] = useState(null);

    useEffect(() => {
        api.get("/dashboard/summary").then((res) => setData(res.data));
    }, []);

    if (!data) return <Loader />;

    return (
        <div className="max-w-5xl mx-auto p-6 grid md:grid-cols-3 gap-6">
            {Object.entries(data).map(([key, value]) => (
                <div key={key} className="bg-white shadow p-6 rounded-xl text-center">
                    <p className="text-gray-500 capitalize">{key.replace("_", " ")}</p>
                    <p className="text-2xl font-bold">{value}</p>
                </div>
            ))}
        </div>
    );
}