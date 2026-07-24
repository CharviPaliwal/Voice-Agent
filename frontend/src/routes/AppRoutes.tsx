import { BrowserRouter, Routes, Route } from "react-router-dom";
import LeadDetailsPage from "@/pages/LeadDetails/LeadDetailsPage";
import DashboardLayout from "../layouts/DashboardLayout";

import DashboardPage from "../pages/Dashboard/DashboardPage";
import LeadsPage from "../pages/Leads/LeadsPage";
import CallsPage from "../pages/Calls/CallsPage";
import AnalyticsPage from "../pages/Analytics/AnalyticsPage";
import SettingsPage from "../pages/Settings/SettingsPage";

export default function AppRoutes() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<DashboardLayout />}>
    <Route path="/" element={<DashboardPage />} />

    <Route path="/leads" element={<LeadsPage />} />

    <Route
        path="/leads/:id"
        element={<LeadDetailsPage />}
    />

    <Route path="/calls" element={<CallsPage />} />
    <Route path="/analytics" element={<AnalyticsPage />} />
    <Route path="/settings" element={<SettingsPage />} />
</Route>
      </Routes>
    </BrowserRouter>
  );
}