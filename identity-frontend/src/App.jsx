
import {useState} from "react";
import Dashboard from "./components/Dashboard";
import "./styles.css";

import {login} from "./api";


function App(){


const [role,setRole]=useState("Secretary");


const roles = {

    Secretary:{
        context:"admin",
        username:"secretary",
        password:"doctor123%"
    },

    // Doctor:{
    //     context:"clinical",
    //     username:"dr.martin",
    //     password:"doctor123%"
    // },
    Doctor:{
        context:"clinical",
        username:"dr.smith",
        password:"doctor123%"
    },

    Researcher:{
        context:"research",
        username:"researcher_1",
        password:"doctor123%"
    }

};


return (

    <div className="app">

        <h1>
            Hospital Identity Portal
        </h1>

        <div className="control">

            <h3>
                Current user:
            </h3>

            <select

                onChange={async e=>{
                    const selected=e.target.value;

                    await login(
                    roles[selected].username,
                    roles[selected].password
                    );

                    setRole(selected);

                }} >
            
                <option>
                    Secretary
                </option>

                <option>
                    Doctor
                </option>

                <option>
                    Researcher
                </option>

            </select>

        </div>

        <Dashboard

        role={role}
        context={roles[role].context}

        />

    </div>

)

}


export default App;