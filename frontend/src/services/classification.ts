import type {
    ClassificationRequest,
    ClassificationResponse
} from "../types/classification";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

export async function classifyTicket(
    payload: ClassificationRequest,
    accessToken: string
): Promise<ClassificationResponse> {

    const response = await fetch(
        `${API_BASE_URL}/classification/predict`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${accessToken}`
            },
            body: JSON.stringify(payload)
        }
    );

    if (response.status === 401) {
        throw new Error("Session expired or invalid. Please log in again.");
    }

    if (response.status === 403) {
        throw new Error("You do not have permission to classify tickets.");
    }

    if (!response.ok) {
        throw new Error(
            `Classification request failed: ${response.status}`
        );
    }

    return await response.json();
}