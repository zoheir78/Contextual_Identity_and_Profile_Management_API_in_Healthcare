import {useEffect,useState} from "react";
import {getPatient} from "../api";


function Dashboard({role,context}){


    const [data,setData]=useState(null);

    const [error,setError]=useState("");

    useEffect(()=>{

        setData(null);
        setError("");

        getPatient(context)

        .then(result=>{
            setData(result);
        })

        .catch(()=>{
            setError(
            "Access denied: this user cannot view this profile"
            );
        })

    },[context]);


    return (

        <div className="dashboard">

            <h2>
                {role} Dashboard
            </h2>

            {
                error &&

                <div className="error">
                {error}
                </div>
            }

            {
                data &&

                <div className="card">

                    {
                        role==="Secretary" &&
                        <>

                        <h3>
                            Administrative Profile
                        </h3>

                        <p>
                            Legal Name: {data.legal_name}
                        </p>

                        <p>
                            Date of Birth: {data.date_of_birth}
                        </p>

                        <p>
                            Address:
                            {data.address}
                        </p>

                        <p>
                            Insurance:
                            {data.insurance}
                        </p>

                        </>

                    }

                    {
                        role==="Doctor" &&

                        <>

                        <h3>
                            Clinical Profile
                        </h3>

                        <p>
                            Preferred name:
                            {data.preferred_name}
                        </p>

                        <p>
                            Allergy:
                            {data.allergy}
                        </p>

                        <p>
                            Blood type:
                            {data.blood_type}
                        </p>

                        </>

                    }

                    {
                        role==="Researcher" &&

                        <>

                        <h3>
                            Research Profile
                        </h3>

                        <p>
                            Anonymous ID:
                            {data.anonymous_id}
                        </p>

                        <p>
                            Age:
                            {data.age}
                        </p>

                        </>

                    }

                </div>

            }

        </div>

    )

}

export default Dashboard;