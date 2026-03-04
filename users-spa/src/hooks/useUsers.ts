import { useEffect, useState } from "react";
import { getUsers } from "../services/usersService";

export interface User {
    id: number;
    name: string;
    surname: string;
    email: string;
}

export function useUsers() {
    const [users, setUsers] = useState<User[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        getUsers()
            .then(setUsers)
            .catch((err) => setError(err.message))
            .finally(() => setLoading(false));
    }, []);

    return { users, loading, error };
}
