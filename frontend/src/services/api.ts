// Centralize HTTP requests and authentication error handling.

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

export class AuthenticationError extends Error {

    constructor() {
        super("Session expired or invalid. Please log in again.");
        this.name = "AuthenticationError";
    }
}

export async function apiRequest<T>(
    path: string,
    options: RequestInit = {},
    accessToken?: string
): Promise<T> {

    const headers = new Headers(options.headers);

    if (options.body) {
        headers.set("Content-Type", "application/json");
    }

    if (accessToken) {
        headers.set("Authorization", `Bearer ${accessToken}`);
    }

    const response = await fetch(
        `${API_BASE_URL}${path}`,
        {
            ...options,
            headers
        }
    );

    if (response.status === 401 && accessToken) {
        throw new AuthenticationError();
    }

    if (response.status === 403) {
        throw new Error("You do not have permission to perform this action.");
    }

    if (!response.ok) {

        const data = await response.json().catch(() => null);

        throw new Error(
            typeof data?.detail === "string"
                ? data.detail
                : `Request failed: ${response.status}`
        );
    }

    return await response.json() as T;
}