import { lazy, Suspense } from "react";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import DashboardLayout from "../layouts/DashboardLayout";

const DashboardPage = lazy(() => import("../pages/Dashboard/DashboardPage"));
const LeadsPage = lazy(() => import("../pages/Leads/LeadsPage"));
const LeadDetailsPage = lazy(() => import("@/pages/LeadDetails/LeadDetailsPage"));
const CallsPage = lazy(() => import("../pages/Calls/CallsPage"));
const AnalyticsPage = lazy(() => import("../pages/Analytics/AnalyticsPage"));
const SettingsPage = lazy(() => import("../pages/Settings/SettingsPage"));

function RouteFallback() {
  return <div className="m-4 h-72 animate-pulse rounded-2xl bg-slate-200/70 sm:m-8" aria-label="Loading page" />;
}

export default function AppRoutes() {
  return (
    <BrowserRouter>
      <Suspense fallback={<RouteFallback />}>
        <Routes>
          <Route element={<DashboardLayout />}>
            <Route path="/" element={<DashboardPage />} />
            <Route path="/leads" element={<LeadsPage />} />
            <Route path="/leads/:id" element={<LeadDetailsPage />} />
            <Route path="/calls" element={<CallsPage />} />
            <Route path="/analytics" element={<AnalyticsPage />} />
            <Route path="/settings" element={<SettingsPage />} />
          </Route>
        </Routes>
      </Suspense>
    </BrowserRouter>
  );
}
