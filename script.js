function sendMessage(){

let message=document.getElementById("message").value;

if(message===""){
return;
}

fetch("/chat",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({message:message})

})

.then(response=>response.json())

.then(data=>{

let chatbox=document.getElementById("chatbox");
let historyList=document.getElementById("historyList");

chatbox.innerHTML="";
historyList.innerHTML="";

data.history.forEach(chat=>{

chatbox.innerHTML+=`
<div class="user">You: ${chat.user}</div>
<div class="bot">Bot: ${chat.bot}</div>
`;

historyList.innerHTML+=`
<div class="history-item">${chat.user}</div>
`;

});

chatbox.scrollTop=chatbox.scrollHeight;

});

document.getElementById("message").value="";

}


function clearChat(){

fetch("/clear",{
method:"POST"
})

.then(response=>response.json())

.then(data=>{

document.getElementById("chatbox").innerHTML="";
document.getElementById("historyList").innerHTML="";

});

}