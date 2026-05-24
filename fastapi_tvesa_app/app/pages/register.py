"""Register page renderer."""

def render_register_page() -> str:
    """Return a simple registration HTML page that posts to /api/users/"""
    return """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width,initial-scale=1" />
    <title>Register - Tvesa Dashboard</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
<div class="container py-5">
  <h1 class="mb-4">Create an account</h1>
  <form id="registerForm" class="w-50">
    <div class="mb-3">
      <label class="form-label">Username</label>
      <input id="username" class="form-control" required />
    </div>
    <div class="mb-3">
      <label class="form-label">Email</label>
      <input id="email" type="email" class="form-control" required />
    </div>
    <div class="mb-3">
      <label class="form-label">Full name</label>
      <input id="full_name" class="form-control" />
    </div>
    <div class="mb-3">
      <label class="form-label">Password</label>
      <input id="password" type="password" class="form-control" required />
    </div>
    <button type="submit" class="btn btn-primary">Register</button>
    <div id="msg" class="mt-3"></div>
  </form>
</div>
<script>
document.getElementById('registerForm').addEventListener('submit', async function(e){
  e.preventDefault();
  const payload = {
    username: document.getElementById('username').value,
    email: document.getElementById('email').value,
    full_name: document.getElementById('full_name').value,
    password: document.getElementById('password').value
  };
  const msg = document.getElementById('msg');
  try {
    const res = await fetch('/api/users/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    const data = await res.json();
    if (res.ok) {
      msg.innerHTML = '<div class="alert alert-success">Registration successful. Please log in.</div>';
    } else {
      msg.innerHTML = '<div class="alert alert-danger">' + (data.detail || data.message || JSON.stringify(data)) + '</div>';
    }
  } catch(err) {
    msg.innerHTML = '<div class="alert alert-danger">Network error</div>';
  }
});
</script>
</body>
</html>"""