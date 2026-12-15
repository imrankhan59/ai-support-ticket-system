export interface LoginRequest {
    email: string;
    password: string;
}

export interface LoginResponse {
    access_token: string;
    token_type: "bearer";
    roles: string[];
}

export interface RegisterRequest {
    full_name: string;
    email: string;
    password: string;
}

export interface UserResponse {
    id: string;
    full_name: string;
    email: string;
    is_active: boolean;
}