import { useEffect, useState } from "react";

export default function useFetch(fetchFn, deps = []) {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    useEffect(() => {
        const load = async () => {
            try {
                const res = await fetchFn();
                setData(res.data);
            } catch (err) {
                setError(err.response?.data?.detail || "Something went wrong");
            } finally {
                setLoading(false);
            }
        };
        load();
    }, deps);

    return { data, loading, error };
}