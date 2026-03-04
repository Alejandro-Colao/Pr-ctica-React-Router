import { Link } from "react-router-dom";
import { useUsers } from "../hooks/useUsers";

function Users() {
    const { users, loading, error } = useUsers();

    if (loading) return <p>Loading users...</p>;
    if (error) return <p>Error: {error}</p>;

    return (
        <div>
            <h2>User List</h2>
            <ul>
                {users.map((user) => (
                    <li key={user.id}>
                        <Link to={`/users/${user.id}`}>
                            {user.name} {user.surname}
                        </Link>
                    </li>
                ))}
            </ul>
        </div>
    );
}

export default Users;
