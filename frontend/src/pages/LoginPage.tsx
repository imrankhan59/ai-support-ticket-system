import { useState } from "react";
import type { FormEvent } from "react";
import { useNavigate } from "react-router-dom";

import { loginUser } from "../services/auth";
import { useAuth } from "../context/AuthContext";

export default function LoginPage() {

    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    const { login } = useAuth();
    const navigate = useNavigate();

    async function handleSubmit(event: FormEvent<HTMLFormElement>) {

        event.preventDefault();

        setLoading(true);
        setError("");

        try {
            const response = await loginUser({
                email,
                password
            });

            login(response);

            if (response.roles.includes("admin")) {
                navigate("/admin", { replace: true });
            } else if (response.roles.includes("employee")) {
                navigate("/dashboard", { replace: true });
            } else if (response.roles.includes("customer")) {
                navigate("/chat", { replace: true });
            } else {
                setError("No supported role assigned.");
            }

        } catch (err) {
            setError(
                err instanceof Error
                    ? err.message
                    : "Login failed"
            );
        } finally {
            setLoading(false);
        }
    }

    return (
        <div className="login-page">

            <h1>AI Support Ticket System</h1>
            <h2>Login</h2>

            <form onSubmit={handleSubmit}>

                <label htmlFor="email">Email</label>
                <input
                    id="email"
                    type="email"
                    value={email}
                    onChange={(event) => setEmail(event.target.value)}
                    autoComplete="email"
                    required
                />

                <label htmlFor="password">Password</label>
                <input
                    id="password"
                    type="password"
                    value={password}
                    onChange={(event) => setPassword(event.target.value)}
                    autoComplete="current-password"
                    maxLength={128}
                    required
                />

                <button type="submit" disabled={loading}>
                    {loading ? "Logging in..." : "Login"}
                </button>

                {error && <p role="alert">{error}</p>}

            </form>
        </div>
    );
}