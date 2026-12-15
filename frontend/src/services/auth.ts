import type {
    LoginRequest,
    LoginResponse,
    RegisterRequest,
    UserResponse
} from "../types/auth";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

export async function loginUser(
    payload: LoginRequest
): Promise<LoginResponse> {

    const response = await fetch(`${API_BASE_URL}/auth/login`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
    });

    if (response.status === 401) {
        throw new Error("Invalid email or password");
    }

    if (response.status === 429) {
        throw new Error("Too many login attempts. Please try again later.");
    }

    if (response.status === 503) {
        throw new Error("Service temporarily unavailable.");
    }

    if (!response.ok) {
        throw new Error("Login failed");
    }

    return await response.json();
}

export async function registerUser(
    payload: RegisterRequest
): Promise<UserResponse> {

    const response = await fetch(`${API_BASE_URL}/auth/register`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
    });

    if (response.status === 409) {
        throw new Error("Email already registered");
    }

    if (response.status === 422) {
        throw new Error("Invalid registration details");
    }

    if (!response.ok) {
        throw new Error("Registration failed");
    }

    return await response.json();
}