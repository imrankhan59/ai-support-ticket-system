// Send authenticated classification requests to the backend.

import type {
    ClassificationRequest,
    ClassificationResponse
} from "../types/classification";

import { apiRequest } from "./api";

export async function classifyTicket(
    payload: ClassificationRequest,
    accessToken: string
): Promise<ClassificationResponse> {

    return apiRequest<ClassificationResponse>(
        "/classification/predict",
        {
            method: "POST",
            body: JSON.stringify(payload)
        },
        accessToken
    );
}