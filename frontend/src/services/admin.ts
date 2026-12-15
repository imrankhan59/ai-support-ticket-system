// Send authenticated employee creation requests to the backend.

import type {
    RegisterRequest,
    UserResponse
} from "../types/auth";

import { apiRequest } from "./api";


export async function createEmployee(
    payload: RegisterRequest,
    accessToken: string
): Promise<UserResponse> {

    return apiRequest<UserResponse>(
        "/admin/employees",
        {
            method: "POST",
            body: JSON.stringify(payload)
        },
        accessToken
    );
}