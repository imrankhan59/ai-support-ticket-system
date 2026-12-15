import { useState } from "react";
import type { FormEvent } from "react";
import { Link, useNavigate } from "react-router-dom";

import { registerUser } from "../services/auth";

export default function RegisterPage() {

    const [fullName, setFullName] = useState("");
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    const navigate = useNavigate();

    async function handleSubmit(event: FormEvent<HTMLFormElement>) {

        event.preventDefault();

        setLoading(true);
        setError("");

        try {
            await registerUser({
                full_name: fullName,
                email,
                password
            });

            navigate("/login", { replace: true });

        } catch (err) {
            setError(
                err instanceof Error
                    ? err.message
                    : "Registration failed"
            );
        } finally {
            setLoading(false);
        }
    }

    return (
        <div className="register-page">

            <h1>Create Account</h1>

            <form onSubmit={handleSubmit}>

                <label htmlFor="fullName">Full Name</label>
                <input
                    id="fullName"
                    type="text"
                    value={fullName}
                    onChange={(event) => setFullName(event.target.value)}
                    autoComplete="name"
                    minLength={2}
                    maxLength={150}
                    required
                />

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
                    autoComplete="new-password"
                    minLength={12}
                    maxLength={128}
                    required
                />

                <button type="submit" disabled={loading}>
                    {loading ? "Creating account..." : "Register"}
                </button>

                {error && <p role="alert">{error}</p>}

            </form>

            <p>
                Already have an account? <Link to="/login">Login</Link>
            </p>

        </div>
    );
}