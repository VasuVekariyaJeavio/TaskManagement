import { useState } from "react";
import api from "../api/axios";
import "./ChangePassword.css";

export default function ChangePassword() {
  const [password, setPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");

  const handleChange = async (e) => {
    e.preventDefault();
    try {
      await api.put("/auth/password", {
        password,
        new_password: newPassword,
      });
      alert("Password changed successfully");
      setPassword("");
      setNewPassword("");
    } catch {
      alert("Password change failed");
    }
  };

  return (
    <div className="change-password-page">
      <form className="change-password-card" onSubmit={handleChange}>
        <h2>Change Password</h2>

        <input
          type="password"
          placeholder="Current Password"
          required
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />

        <input
          type="password"
          placeholder="New Password"
          required
          value={newPassword}
          onChange={(e) => setNewPassword(e.target.value)}
        />

        <button type="submit">Update Password</button>
      </form>
    </div>
  );
}
