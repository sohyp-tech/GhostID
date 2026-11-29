import { useState, useEffect } from 'react';
import { Link, useNavigate } from "react-router-dom";
import axios from "axios";
import '../App.css'

axios.defaults.withCredentials = true;


export function Me() {
    const navigate = useNavigate();
    const [user, setUser] = useState(null);
    useEffect(() => {
            const getUser = async () => {
                try {
                    const response = await axios.get("http://127.0.0.1:8000/auth/users/me");
                    setUser(response.data);
                } catch {
                    navigate("/login")
                }
            }
            getUser();
        }, []);
    if (!user) return <span> loading ... </span>
    return (
        <div className="profile">
            <div className="edit-and-logout-absolute-btns-box">
              <Link to="/edit_profile">
                <button className="edit-profile">edit</button>
              </Link>
              <Link to="/logout">
                <button className="logout">logout</button>
              </Link>
            </div>
            <img src={`http://127.0.0.1:8000${user.photo_url}`} className="user-img"/>
            <div className="infos"> 
                <span className="user-name">{user.name}</span>
                <span className="user-description">{user.description}</span>
                <span className="user-email">{user.email}</span>
                <span className="user-phone-number">{user.phone_number}</span>
            </div>
        </div>
    )
}

export function Edit() {
    const navigate = useNavigate();
    async function submit(e) {
        e.preventDefault();
        try {
            await axios.put("http://127.0.0.1:8000/auth/edit_profile", new FormData(e.target));
            navigate("/dashbord");
        } catch (err) {
            console.log(err);
        }
        
    }
    const [user, setUser] = useState(null);
    useEffect(() => {
            const getUser = async () => {
                try {
                    const response = await axios.get("http://127.0.0.1:8000/auth/users/me");
                    setUser(response.data);
                } catch {
                    navigate("/login")
                }
            }
            getUser();
        }, []);
    if (!user) return <span> loading ... </span>
    return (
    <form onSubmit={submit} className="edit-form">
      <input name="user_name" type="text" placeholder="Name ..."  defaultValue={user.name}/>
      <input name="user_phone_number" type="text" placeholder="Phone Number ..." defaultValue={user.phone_number}/>
      <input name="user_email" type="email" placeholder="Email ..." defaultValue={user.email}/>
      <input name = "user_password" type="password" placeholder="Password ..." required/>
      <input name="user_description" type="text" placeholder="description" defaultValue={user.description}/>
      <button className="send">edit</button>
    </form>
    )
}

export function Delete() {
    const navigate = useNavigate();
    async function logout() {
        try {
            await axios.delete("http://127.0.0.1:8000/auth/logout");
            navigate("/login");
        } catch (err) {
            console.error(err);
        }
    }
    return (
        <div className="logout-box">
          <span className="sure">Are you sure you want to logout ?</span>
          <div className="btns-cont">
            <button className="logout-btn" onClick={ logout } >yes</button>
            <button className="no" onClick={ () => navigate("/dashbord") }>no</button>
          </div>
        </div>
    )
}