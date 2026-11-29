import { useState } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";
import '../App.css';

axios.defaults.withCredentials = true;

export function Register() {

    const [FileName, setFileName] = useState("");
    
    const navigate = useNavigate();
    async function submit(e) {
        e.preventDefault();
        try {
            await axios.post("http://127.0.0.1:8000/auth/register", new FormData(e.target));
            console.log(true);
            navigate("/login");
        } catch (err) {
            if (err.response && err.response.status === 409) alert("has signuped before.");
            console.log(err);
        }
        
    }
    return (
    <form onSubmit={submit} className="register-form">
      <input name="user_name" type="text" placeholder="Name ..." required/>
      <input name="user_phone_number" type="text" placeholder="Phone Number ..." required/>
      <input name="user_email" type="email" placeholder="Email ..." required/>
      <input name = "user_password" type="password" placeholder="Password ..." required/>
      <input name="user_description" type="text" placeholder="description" required/>
      <label className="upload"> { FileName || "chose image" } 
        <input type="file" name="user_img_url" accept="image/*"  onChange={ (e) => setFileName(e.target.files[0].name || "") } hidden />
      </label>
      <button className="send">send</button>
    </form>
    )
}

export function Login() {

    const navigate = useNavigate();
    async function submit(e) {
        e.preventDefault();
        try {
            await axios.post("http://127.0.0.1:8000/auth/signin", new FormData(e.target));
            navigate("/dashbord");
        } catch (err) {
            if (err.response && err.response.status === 409) { console.log(err); }
        }
        
    }
    return (
    <form onSubmit={submit} className="login-form">
      <input name="user_email" type="email" placeholder="Email ..." required/>
      <input name = "user_password" type="password" placeholder="Password ..." required/>
      <button className="send">send</button>
    </form>
    )
}