import { Routes, Route, Navigate } from "react-router-dom";

import ClassificationDashboard from "./pages/ClassificationDashboard";
import LoginPage from "./pages/LoginPage";
import RegisterPage from "./pages/RegisterPage";
import AdminDashboard from "./pages/AdminDashboard";

import ProtectedRoute from "./components/ProtectedRoute";
import LogoutButton from "./components/LogoutButton";

import "./App.css";


function App() {

    return (
        <Routes>

            <Route
                path="/login"
                element={<LoginPage />}
            />

            <Route
                path="/register"
                element={<RegisterPage />}
            />

            <Route
                path="/dashboard"
                element={
                    <ProtectedRoute allowedRoles={["employee", "admin"]}>
                        <ClassificationDashboard />
                    </ProtectedRoute>
                }
            />

            <Route
                path="/admin"
                element={
                    <ProtectedRoute allowedRoles={["admin"]}>
                        <AdminDashboard />
                    </ProtectedRoute>
                }
            />

            <Route
                path="/chat"
                element={
                    <ProtectedRoute allowedRoles={["customer"]}>
                        <LogoutButton />
                        <h1>Customer Chat</h1>
                    </ProtectedRoute>
                }
            />

            <Route
                path="/unauthorized"
                element={<h1>403 — Access Denied</h1>}
            />

            <Route
                path="/"
                element={<Navigate to="/login" replace />}
            />

        </Routes>
    );
}

export default App;