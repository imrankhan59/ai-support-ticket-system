// Provide an authenticated employee interface for submitting
// and inspecting ticket classifications.

import { useState } from "react";
import type { FormEvent } from "react";
import { useNavigate } from "react-router-dom";

import { classifyTicket } from "../services/classification";
import type { ClassificationResponse } from "../types/classification";
import { useAuth } from "../context/AuthContext";
import { AuthenticationError } from "../services/api";
import LogoutButton from "../components/LogoutButton";


export default function ClassificationDashboard() {

    const { accessToken, logout } = useAuth();
    const navigate = useNavigate();

    const [subject, setSubject] = useState("");
    const [description, setDescription] = useState("");

    const [result, setResult] =
        useState<ClassificationResponse | null>(null);

    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");


    async function handleSubmit(event: FormEvent<HTMLFormElement>) {

        event.preventDefault();

        setLoading(true);
        setError("");
        setResult(null);

        try {

            if (!accessToken) {
                throw new Error("Please log in first.");
            }

            const response = await classifyTicket(
                {
                    subject,
                    description
                },
                accessToken
            );

            setResult(response);

        } catch (err) {

            if (err instanceof AuthenticationError) {
                logout();
                navigate("/login", { replace: true });
                return;
            }

            setError(
                err instanceof Error
                    ? err.message
                    : "An unexpected error occurred."
            );

        } finally {

            setLoading(false);
        }
    }


    return (
        <main className="dashboard">

            <LogoutButton />

            <h1>CloudDesk Support Dashboard</h1>
            <p>AI Ticket Classification</p>

            <section className="card">

                <h2>Submit Ticket</h2>

                <form onSubmit={handleSubmit}>

                    <label htmlFor="subject">Subject</label>

                    <input
                        id="subject"
                        value={subject}
                        onChange={(event) =>
                            setSubject(event.target.value)
                        }
                        maxLength={200}
                        required
                    />

                    <label htmlFor="description">Description</label>

                    <textarea
                        id="description"
                        value={description}
                        onChange={(event) =>
                            setDescription(event.target.value)
                        }
                        maxLength={5000}
                        rows={6}
                        required
                    />

                    <button type="submit" disabled={loading}>
                        {loading ? "Classifying..." : "Classify Ticket"}
                    </button>

                </form>

                {error && (
                    <p className="error" role="alert">{error}</p>
                )}

            </section>

            {result && (

                <section className="card">

                    <h2>Classification Result</h2>

                    <p>
                        Final Category:{" "}
                        <strong>
                            {result.category ?? "Pending Review"}
                        </strong>
                    </p>

                    <p>Local Category: {result.local_category}</p>

                    <p>
                        Local Confidence:{" "}
                        {(result.local_confidence * 100).toFixed(2)}%
                    </p>

                    <p>
                        LLM Category: {result.llm_category ?? "Not used"}
                    </p>

                    <p>Route: {result.route}</p>

                    <p>Total Tokens: {result.total_tokens}</p>

                    <p>
                        Latency: {result.latency_ms.toFixed(2)} ms
                    </p>

                    <p>
                        Human Review Required:{" "}
                        {result.requires_human_review ? "Yes" : "No"}
                    </p>

                    {result.error && (
                        <p className="error">{result.error}</p>
                    )}

                </section>
            )}

        </main>
    );
}