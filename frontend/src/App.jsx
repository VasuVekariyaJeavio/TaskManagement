import { BrowserRouter, Routes, Route } from "react-router-dom";

import Login from "./auth/Login";
import Register from "./auth/Register";
import ChangePassword from "./auth/ChangePassword";
import TaskList from "./tasks/TaskList";
import CreateTask from "./tasks/CreateTask";
import EditTask from "./tasks/EditTask";
import Navbar from "./components/Navbar";
import ProtectedRoute from "./utils/ProtectedRoute";

export default function App() {
  return (
    <BrowserRouter>
      <Navbar />

      <Routes>
        <Route path="/login" element={<Login />} />
        <Route path="/register" element={<Register />} />

        <Route path="/" element={
          <ProtectedRoute><TaskList /></ProtectedRoute>
        } />

        <Route path="/create" element={
          <ProtectedRoute><CreateTask /></ProtectedRoute>
        } />

        <Route path="/edit/:id" element={
          <ProtectedRoute><EditTask /></ProtectedRoute>
        } />

        <Route path="/change-password" element={
          <ProtectedRoute><ChangePassword /></ProtectedRoute>
        } />
      </Routes>
    </BrowserRouter>
  );
}
