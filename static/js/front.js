document.getElementById("greetForm").addEventListener("submit",function(e){
    e.preventDefault()
    const name=document.getElementById("name").value;

    fetch("/greeting",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            name:name
        })
    })
    .then(res=>res.json())
    .then(data=>{
        if(data.error){
            document.getElementById("result").innerText=""
            document.getElementById("error").innerText=data.error
        } else {
            document.getElementById("error").innerText=""
            document.getElementById("result").innerText=data.result
        }
    })

});
