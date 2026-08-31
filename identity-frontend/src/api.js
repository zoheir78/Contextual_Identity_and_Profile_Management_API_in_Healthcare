// const API = "http://127.0.0.1:8000/api";


// export async function getPatient(context){

//     const response = await fetch(
//         `${API}/patient/1/${context}/`
//     );


//     if(!response.ok){
//         throw new Error("Access denied");
//     }


//     return response.json();
// }


////////////////////////////////////
////////    2         ////////////
//////////////////////////////////

const API = "http://127.0.0.1:8000/api";


// export async function login(username,password){

//     const response = await fetch(
//         `${API}/token/`,
//         {
//             method:"POST",
//             headers:{
//                 "Content-Type":"application/json"
//             },
//             body:JSON.stringify({
//                 username,
//                 password
//             })
//         }
//     );


//     const data = await response.json();

//     localStorage.setItem(
//         "token",
//         data.access
//     );

// }

export async function login(username,password){

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/api/token/",
            {
                method:"POST",

                headers:{
                    "Content-Type":"application/json"
                },

                body: JSON.stringify({
                    username,
                    password
                })
            }
        );


        console.log("Status:", response.status);


        const data = await response.json();


        console.log("Token response:", data);


        if(response.ok){

            localStorage.setItem(
                "token",
                data.access
            );

            return true;
        }


        return false;


    } catch(error){

        console.log(
            "LOGIN ERROR:",
            error
        );

        return false;
    }

}



// export async function getPatient(context){


//     const token = localStorage.getItem("token");


//     const response = await fetch(
//         `${API}/patient/1/${context}/`,
//         {
//             headers:{
//                 Authorization:
//                 `Bearer ${token}`
//             }
//         }
//     );


//     if(!response.ok){
//         throw new Error("Access denied");
//     }


//     return response.json();

// }

export async function getPatient(context){

    const token = localStorage.getItem("token");

    console.log("TOKEN SENT:", token);


    const response = await fetch(
        `http://127.0.0.1:8000/api/patient/1/${context}/`,
        {
            method:"GET",

            headers:{
                "Authorization": `Bearer ${token}`,
                "Content-Type":"application/json"
            }
        }
    );


    if(!response.ok){
        throw new Error("Access denied");
    }


    return response.json();
}