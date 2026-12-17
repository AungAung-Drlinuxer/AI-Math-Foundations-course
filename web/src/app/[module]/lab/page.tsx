import Link from "next/link";
import { notFound } from "next/navigation";
import LabRunner from "@/components/LabRunner";
import { course, getModule } from "@/lib/content";

export const dynamicParams = false;

export function generateStaticParams() {
  return course.modules.map((m) => ({ module: m.slug }));
}

export default async function LabPage({ params }: { params: Promise<{ module: string }> }) {
  const { module } = await params;
  const mod = getModule(module);
  if (!mod) notFound();
  return (
    <>
      <div className="lab-intro">
        <h2>Lab — {mod.short}</h2>
        <p>
          အောက်ပါ code ကို တိုက်ရိုက် ပြင်နိုင်သည်။ <strong>Run</strong> နှိပ်လျှင် သင်၏ browser ထဲတွင်
          Pyodide (Python 3.14 in WebAssembly) ဖြင့် run ပြီး output ကို အောက်တွင် ပြမည်။ Exercise ၄ ခုလုံး{" "}
          <code>[OK]</code> ထွက်လျှင် အလိုအလျောက် မှတ်ထားမည်။ Exercise ဖော်ပြချက်ကို{" "}
          <Link href={`/${mod.slug}/exercise/`}>လေ့ကျင့်ခန်း</Link> တွင်လည်းကောင်း၊ အဖြေကို{" "}
          <Link href={`/${mod.slug}/solution/`}>အဖြေ</Link> တွင်လည်းကောင်း ကြည့်နိုင်သည်။
        </p>
      </div>
      <LabRunner key={mod.slug} slug={mod.slug} initialCode={mod.lab} moduleTitle={mod.title} />
    </>
  );
}
