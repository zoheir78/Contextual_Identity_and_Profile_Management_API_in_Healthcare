import {useEffect, useState} from "react";
import {getPatient} from "../api";

function Dashboard({role, context, patientId}){

const [data, setData] = useState(null);
const [error, setError] = useState("");

useEffect(() => {

    setData(null);
    setError("");

    getPatient(patientId, context)
        .then(result => {
            setData(result);
        })
        .catch(() => {
            setError(
                "Access denied: this user cannot view this profile"
            );
        });

}, [context, patientId,]);

return (

    <div className="dashboard">

        <div className="dashboard-header">

            <h2>
                {role} Dashboard
            </h2>

            <p>
                Contextual patient information
            </p>

        </div>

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
                    role === "Secretary" &&

                    <>
                        <div className="card-header">
                            <h3>
                                Administrative Profile
                            </h3>

                            <span>
                                Administrative Access
                            </span>
                        </div>

                        <div className="profile-row">
                            <strong>Legal Name</strong>
                            <span>{data.legal_name}</span>
                        </div>

                        <div className="profile-row">
                            <strong>Date of Birth</strong>
                            <span>{data.date_of_birth}</span>
                        </div>

                        <div className="profile-row">
                            <strong>Address</strong>
                            <span>{data.address}</span>
                        </div>

                        <div className="profile-row">
                            <strong>Insurance</strong>
                            <span>{data.insurance}</span>
                        </div>
                    </>
                }

                {
                    role === "Doctor" &&

                    <>
                        <div className="card-header">
                            <h3>
                                Clinical Profile
                            </h3>

                            <span>
                                Clinical Access
                            </span>
                        </div>

                        <div className="profile-row">
                            <strong>Preferred Name</strong>
                            <span>{data.preferred_name}</span>
                        </div>

                        <div className="profile-row">
                            <strong>Allergy</strong>
                            <span>{data.allergy}</span>
                        </div>

                        <div className="profile-row">
                            <strong>Blood Type</strong>
                            <span>{data.blood_type}</span>
                        </div>
                    </>
                }

                {
                    role === "Researcher" &&

                    <>
                        <div className="card-header">
                            <h3>
                                Research Profile
                            </h3>

                            <span>
                                Anonymized Access
                            </span>
                        </div>

                        <div className="profile-row">
                            <strong>Anonymous ID</strong>
                            <span>{data.anonymous_id}</span>
                        </div>

                        <div className="profile-row">
                            <strong>Age</strong>
                            <span>{data.age}</span>
                        </div>
                    </>
                }

            </div>
        }

        <div className="access-info">

            <span>
                🔒
            </span>

            Access controlled according to user role and context.

        </div>

    </div>

);

}

export default Dashboard;
