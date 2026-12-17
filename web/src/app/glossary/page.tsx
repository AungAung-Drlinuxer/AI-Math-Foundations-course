import GlossaryView from "@/components/GlossaryView";
import { course } from "@/lib/content";

export const metadata = { title: "Glossary — AI Math Foundations" };

export default function GlossaryPage() {
  return (
    <div>
      <header className="page-head">
        <div className="page-kicker">ဝေါဟာရပေါင်းချုပ်</div>
        <h1>Glossary</h1>
      </header>
      <p className="glossary-lead">
        Course တစ်ခုလုံး၏ technical term များကို တစ်နေရာတည်းတွင် ရှာဖွေနိုင်သည်။ Term ကို English အတိုင်းထားပြီး
        မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။ Module အလိုက် စစ်ထုတ်နိုင်သည်။
      </p>
      <GlossaryView md={course.glossary} />
    </div>
  );
}
