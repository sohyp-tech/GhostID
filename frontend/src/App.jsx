import { useEffect } from "react";
import { HashRouter, Routes, Route, Link, useLocation, useNavigate } from "react-router-dom";
import { Register, Login } from './pages/Login.jsx';
import { Me, Edit, Delete } from './pages/Profile.jsx';
import axios from "axios";
import './App.css';

function Home() {
  const navigate = useNavigate();

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/auth/users/me", { withCredentials: true })
      .then(() => navigate("/dashbord", { replace: true }))
      .catch(() => navigate("/login", { replace: true }));
  }, []);

  return <p>loading...</p>;
}

function Navbar() {
  const loc = useLocation();
  const paths = ["/", "/register", "/login"]
  if ( paths.includes(loc.pathname) ) {
    return (
      <nav className="navbar">
        <Link to="/register">Signup</Link>
        <Link to="/login">Login</Link>
      </nav>
    )
  } else {
    return null;
  }
}

function App() {
  return (
    <HashRouter>
      <Navbar />
      <Routes>
         <Route path="/" element={ <Home /> } />
        <Route path="/register" element={<Register />} />
        <Route path="/login" element={<Login />} />
        <Route path="/dashbord" element={<Me />} />
        <Route path="/edit_profile" element={<Edit />} />
        <Route path="/logout" element={<Delete />} />
      </Routes>
    </HashRouter>
  );
}

export default App;