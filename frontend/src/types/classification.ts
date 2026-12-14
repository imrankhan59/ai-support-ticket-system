// Define the data exchanged between React and the classification API.

export interface ClassificationRequest {
    subject: string;
    description: string;
}

export interface ClassificationResponse {
    category: string | null;
    local_category: string;
    local_confidence: number;
    llm_category: string | null;
    route: "local" | "llm" | "human_review";
    requires_human_review: boolean;
    total_tokens: number;
    latency_ms: number;
    error: string | null;
}