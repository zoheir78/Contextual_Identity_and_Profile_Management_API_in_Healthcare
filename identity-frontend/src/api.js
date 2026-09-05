const API = "http://127.0.0.1:8000/api";


export async function login(username, password){

    try{

        const response = await fetch(
            `${API}/token/`,
            {
                method:"POST",

                headers:{
                    "Content-Type":"application/json"
                },

                body:JSON.stringify({
                    username,
                    password
                })
            }
        );

        const data = await response.json();

        console.log("Login status:", response.status);

        if(response.ok){

            localStorage.setItem(
                "token",
                data.access
            );

            return true;
        }

        console.log("Login failed:", data);

        return false;

    }catch(error){

        console.log(
            "LOGIN ERROR:",
            error
        );

        return false;
    }
}


export async function getPatient(patientId, context){

    const token = localStorage.getItem("token");

    const response = await fetch(
        `${API}/patient/${patientId}/${context}/`,
        {
            method:"GET",
            headers:{
                "Authorization":`Bearer ${token}`,
                "Content-Type":"application/json"
            }
        }
    );

    if(!response.ok){
        throw new Error("Access denied");
    }

    return response.json();
}

export async function getPatients(){

    const token = localStorage.getItem("token");

    const response = await fetch(
        `${API}/patients/`,
        {
            method:"GET",
            headers:{
                "Authorization":`Bearer ${token}`,
                "Content-Type":"application/json"
            }
        }
    );

    if(!response.ok){
        throw new Error("Unable to load patients");
    }

    return response.json();
}