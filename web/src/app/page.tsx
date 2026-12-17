import HomeDashboard from "@/components/HomeDashboard";
import { navModules } from "@/lib/content";

export default function HomePage() {
  return <HomeDashboard modules={navModules} />;
}
