// Send classification requests to the FastAPI backend.

import type {
    ClassificationRequest,
    ClassificationResponse
} from "../types/classification";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

export async function classifyTicket(
    payload: ClassificationRequest
): Promise<ClassificationResponse> {

    const response = await fetch(
        `${API_BASE_URL}/classification/predict`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        }
    );

    if (!response.ok) {
        throw new Error(
            `Classification request failed: ${response.status}`
        );
    }

    return await response.json();
}