
import {useEffect, useState} from "react";
import Dashboard from "./components/Dashboard";
import "./styles.css";

import {login, getPatients} from "./api";

function App(){


const [role,setRole]=useState("Secretary");
const [patientId, setPatientId] = useState(null);
const [patients, setPatients] = useState([]);

useEffect(() => {

    getPatients()
        .then(result => {

            setPatients(result);

            if (result.length > 0) {
                setPatientId(result[0].id);
            }

        })
        .catch(error => {
            console.log("Unable to load patients:", error);
        });

}, []);


const roles = {

    Secretary:{
        context:"admin",
        username:"secretary",
        password:"doctor123%"
    },

    Doctor:{
        context:"clinical",
        username:"dr.martin",
        password:"doctor123%"
    },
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

            <h3>
                Current patient:
            </h3>

            <select
                value={patientId}
                onChange={e => {
                    setPatientId(Number(e.target.value));
                }}
            >

                {
                    patients.map(patient => (

                        <option
                            key={patient.id}
                            value={patient.id}
                        >
                            Patient {patient.id}                            
                        </option>

                    ))
                }

            </select>

        </div>

        <Dashboard
            role={role}
            context={roles[role].context}
            patientId={patientId}
        />

    </div>

)

}


export default App;