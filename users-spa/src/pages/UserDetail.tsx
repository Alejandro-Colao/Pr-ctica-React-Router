import { useParams, Link } from "react-router-dom";
import { useUsers } from "../hooks/useUsers";

function UserDetail() {
    const { id } = useParams();
    const { users, loading, error } = useUsers();

    if (loading) return <p>Loading user details...</p>;
    if (error) return <p>Error: {error}</p>;

    const user = users.find((u) => u.id === Number(id));

    if (!user) return <p>User not found</p>;

    return (
        <div>
            <h2>
                {user.name} {user.surname}
            </h2>
            <p>Email: {user.email}</p>
            <Link to="/users">Back to Users</Link>
        </div>
    );
}

export default UserDetail;
