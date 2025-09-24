<script setup lang="ts">
import axios from "axios";
import { ref } from "vue";

const email = ref("");
const password = ref("");
const status = ref<string>("");

async function ensureCsrf() {
  await axios.get("/api/csrf/", { withCredentials: true });
}

async function login() {
  status.value = "Logging in...";
  try {
    await ensureCsrf();
    await axios.post(
      "/api/auth/login/",
      { email: email.value, password: password.value },
      { withCredentials: true, headers: { "X-Requested-With": "XMLHttpRequest" } }
    );
    const me = await axios.get("/api/auth/me/", { withCredentials: true });
    status.value = `Logged in as: ${me.data.username}`;
  } catch (e: any) {
    status.value = e?.response?.data?.error || "Login failed";
  }
}

async function logout() {
  await axios.post("/api/auth/logout/", {}, { withCredentials: true });
  status.value = "Logged out";
}
</script>

<template>
  <div class="about">
    <h1>This is an about page</h1>
  </div>
  <main style="max-width: 420px; margin: 4rem auto; font-family: system-ui;">
    <h1>Login</h1>
    <form @submit.prevent="login">
      <label>Email</label>
      <input v-model="email" type="email" required style="display:block; width:100%; margin-bottom:8px" />
      <label>Password</label>
      <input v-model="password" type="password" required style="display:block; width:100%; margin-bottom:8px" />
      <button type="submit">Login</button>
      <button type="button" @click="logout" style="margin-left:8px">Logout</button>
    </form>
    <p style="margin-top:12px">{{ status }}</p>
  </main>
</template>

<style>
@media (min-width: 1024px) {
  .about {
    min-height: 100vh;
    display: flex;
    align-items: center;
  }
}
</style>
