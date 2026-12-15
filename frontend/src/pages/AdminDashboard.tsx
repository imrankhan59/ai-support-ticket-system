// Allow administrators to create employee accounts.

import { useState } from "react";
import type { FormEvent } from "react";
import { useNavigate } from "react-router-dom";

import { createEmployee } from "../services/admin";
import { AuthenticationError } from "../services/api";
import { useAuth } from "../context/AuthContext";
import LogoutButton from "../components/LogoutButton";


export default function AdminDashboard() {

    const { accessToken, logout } = useAuth();
    const navigate = useNavigate();

    const [fullName, setFullName] = useState("");
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");

    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");
    const [success, setSuccess] = useState("");


    async function handleSubmit(event: FormEvent<HTMLFormElement>) {

        event.preventDefault();

        setLoading(true);
        setError("");
        setSuccess("");

        try {

            if (!accessToken) {
                throw new AuthenticationError();
            }

            const employee = await createEmployee(
                {
                    full_name: fullName,
                    email,
                    password
                },
                accessToken
            );

            setSuccess(
                `Employee ${employee.full_name} created successfully.`
            );

            setFullName("");
            setEmail("");
            setPassword("");

        } catch (err) {

            if (err instanceof AuthenticationError) {
                logout();
                navigate("/login", { replace: true });
                return;
            }

            setError(
                err instanceof Error
                    ? err.message
                    : "Employee creation failed."
            );

        } finally {

            setLoading(false);
        }
    }


    return (
        <main className="dashboard">

            <LogoutButton />

            <h1>CloudDesk Admin Dashboard</h1>
            <p>Employee Management</p>

            <section className="card">

                <h2>Create Employee</h2>

                <form onSubmit={handleSubmit}>

                    <label htmlFor="fullName">Full Name</label>

                    <input
                        id="fullName"
                        type="text"
                        value={fullName}
                        onChange={(event) =>
                            setFullName(event.target.value)
                        }
                        minLength={2}
                        maxLength={150}
                        required
                    />

                    <label htmlFor="email">Email</label>

                    <input
                        id="email"
                        type="email"
                        value={email}
                        onChange={(event) =>
                            setEmail(event.target.value)
                        }
                        required
                    />

                    <label htmlFor="password">Password</label>

                    <input
                        id="password"
                        type="password"
                        value={password}
                        onChange={(event) =>
                            setPassword(event.target.value)
                        }
                        autoComplete="new-password"
                        minLength={12}
                        maxLength={128}
                        required
                    />

                    <button type="submit" disabled={loading}>
                        {loading
                            ? "Creating Employee..."
                            : "Create Employee"}
                    </button>

                </form>

                {error && (
                    <p className="error" role="alert">
                        {error}
                    </p>
                )}

                {success && (
                    <p className="success" role="status">
                        {success}
                    </p>
                )}

            </section>

        </main>
    );
}