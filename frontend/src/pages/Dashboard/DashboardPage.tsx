import PageContainer from "@/components/layout/PageContainer";
import SectionHeader from "@/components/common/SectionHeader";
import StatsGrid from "@/components/dashboard/sections/StatsGrid";
import DashboardContent from "@/components/dashboard/sections/DashboardContent";
import DashboardOverview from "@/components/dashboard/sections/DashboardOverview";
export default function DashboardPage() {
  return (
    <PageContainer>
      <SectionHeader
        title="Dashboard"
        subtitle="Welcome back to Sarah AI."
      />

      <StatsGrid />
      <DashboardOverview />
      <DashboardContent />
    </PageContainer>
  );
}