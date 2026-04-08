const API = "http://127.0.0.1:5000/users";
let currentUserId = null;
async function addUser() {
    const name = document.getElementById("name").value;
    const email = document.getElementById("email").value;
    const age = document.getElementById("age").value;
    
    let method = "POST";
    let url = API;

    if (currentUserId) {
        method = "PUT";
        url = `${API}/${currentUserId}`;
    }

    const res = await fetch(url, {
        method: method,
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, email, age })
    });


    const data = await res.json();

    document.getElementById("message").innerText = data.message;
    document.getElementById("message").style.color = data.success ? "green" : "red";

    currentUserId = null;
    
    document.getElementById("name").value = "";
    document.getElementById("email").value = "";
    document.getElementById("age").value = "";

    loadUsers();
}

async function loadUsers() {
    const res = await fetch(API);
    const users = await res.json();

    const container = document.getElementById("users");
    container.innerHTML = "";

    users.forEach(user => {
        container.innerHTML += `
    <tr>
        <td>${user.name}</td>
        <td>${user.email}</td>
        <td>${user.age}</td>
        <td>
            <button class="edit" onclick="editUser('${user._id}', '${user.name}', '${user.email}', '${user.age}')">Edit</button>
            <button class="delete" onclick="deleteUser('${user._id}')">Delete</button>
        </td>
    </tr>
    `;
    });
}

async function deleteUser(id) {
    await fetch(`${API}/${id}`, {
        method: "DELETE"
    });
    loadUsers();
}
async function editUser(id, name, email, age) {
    document.getElementById("name").value = name;
    document.getElementById("email").value = email;
    document.getElementById("age").value = age;

    currentUserId = id; 

}

loadUsers();