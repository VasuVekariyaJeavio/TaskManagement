import { Link } from "react-router-dom";
import { logout, isAuthenticated } from "../utils/auth";
import "./Navbar.css";

export default function Navbar() {
  const loggedIn = isAuthenticated();

  return (
    <div className="navbar">
      <h2 className="logo">TaskManager</h2>

      <div className="nav-links">
        {!loggedIn ? (
          <>
            <Link to="/login">Login</Link>
            <Link to="/register">Register</Link>
          </>
        ) : (
          <>
            <Link to="/">Tasks</Link>
            <Link to="/create">Create Task</Link>
            <Link to="/change-password">Change Password</Link>
            <button className="logout-btn" onClick={logout}>
              Logout
            </button>
          </>
        )}
      </div>
    </div>
  );
}
