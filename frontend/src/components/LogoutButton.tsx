// Clear authentication state and redirect the user to login.

import { useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function LogoutButton() {

    const { logout } = useAuth();
    const navigate = useNavigate();

    function handleLogout() {
        logout();
        navigate("/login", { replace: true });
    }

    return (
        <button type="button" onClick={handleLogout}>
            Logout
        </button>
    );
}