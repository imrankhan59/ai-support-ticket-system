import { createContext, useContext, useState } from "react";
import type { ReactNode } from "react";
import type { LoginResponse } from "../types/auth";

interface AuthContextType {
    accessToken: string | null;
    roles: string[];
    isAuthenticated: boolean;
    login: (response: LoginResponse) => void;
    logout: () => void;
}

const AuthContext = createContext<AuthContextType | undefined>(
    undefined
);

export function AuthProvider({ children }: { children: ReactNode }) {

    const [accessToken, setAccessToken] = useState<string | null>(null);
    const [roles, setRoles] = useState<string[]>([]);

    function login(response: LoginResponse) {
        setAccessToken(response.access_token);
        setRoles(response.roles);
    }

    function logout() {
        setAccessToken(null);
        setRoles([]);
    }

    return (
        <AuthContext.Provider
            value={{
                accessToken,
                roles,
                isAuthenticated: accessToken !== null,
                login,
                logout
            }}
        >
            {children}
        </AuthContext.Provider>
    );
}

export function useAuth() {
    const context = useContext(AuthContext);

    if (context === undefined) {
        throw new Error("useAuth must be used within AuthProvider");
    }

    return context;
}