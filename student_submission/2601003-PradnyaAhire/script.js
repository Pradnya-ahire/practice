async function add(){
    num1=Number(document.getElementById("num1").value)
    num2=Number(document.getElementById("num2").value)
    console.log(num1,num2)
    const response= await fetch("http://127.0.0.1:8000/add",{
        method:"POST",
        header:{
            "Content-type":"application/json"
        },
        body:JSON.stringify({
            num1:num1,
            num2:num2,
        }),
    });
    const data=await response.json();
    console.log(data.result);

}

function sub(){
    num1=Number(document.getElementById("num1").value)
    num2=Number(document.getElementById("num2").value)
    console.log(num1,num2)

}

function mul(){
    num1=Number(document.getElementById("num1").value)
    num2=Number(document.getElementById("num2").value)
    console.log(num1,num2)

}

function div(){
    num1=Number(document.getElementById("num1").value)
    num2=Number(document.getElementById("num2").value)
    console.log(num1,num2)

}