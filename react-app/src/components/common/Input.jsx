export default function Input({ label, ...props }) {
    return (
        <div className="flex flex-col gap-1 mb-3">
            <label className="text-sm font-medium text-gray-700">{label}</label>
            <input
                className="border rounded-lg px-3 py-2 focus:ring-2 focus:ring-blue-500 outline-none"
                {...props}
            />
        </div>
    );
}