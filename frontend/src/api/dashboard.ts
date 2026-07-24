import api from "./client";

export async function getDashboardStats() {
  const { data } = await api.get("/dashboard/stats");
  return data;
}

export async function getRecentLeads() {
  const { data } = await api.get("/dashboard/recent-leads");
  return data;
}

export async function getRecentCalls() {
  const { data } = await api.get("/dashboard/recent-calls");
  return data;
}

