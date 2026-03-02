export default function ErrorState({ message }) {
    return (
        <div className="text-red-600 bg-red-100 p-4 rounded-lg">
            {message}
        </div>
    );
}