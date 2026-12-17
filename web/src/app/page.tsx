import HomeDashboard from "@/components/HomeDashboard";
import { navCourses } from "@/lib/content";

export default function HomePage() {
  return <HomeDashboard courses={navCourses} />;
}