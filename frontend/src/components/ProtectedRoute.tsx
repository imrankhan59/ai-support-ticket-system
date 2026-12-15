import type { ReactNode } from "react";
import { Navigate } from "react-router-dom";

import { useAuth } from "../context/AuthContext";

interface ProtectedRouteProps {
    children: ReactNode;
    allowedRoles: string[];
}

export default function ProtectedRoute({
    children,
    allowedRoles
}: ProtectedRouteProps) {

    const { isAuthenticated, roles } = useAuth();

    if (!isAuthenticated) {
        return <Navigate to="/login" replace />;
    }

    const hasAllowedRole = roles.some(
        (role) => allowedRoles.includes(role)
    );

    if (!hasAllowedRole) {
        return <Navigate to="/unauthorized" replace />;
    }

    return <>{children}</>;
}