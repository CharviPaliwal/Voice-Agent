import api from "./client";

export async function getLeads() {
  console.log("VITE_API_URL:", import.meta.env.VITE_API_URL);

  const response = await api.get("/leads");

  console.log("Response:", response);

  return response.data;
}