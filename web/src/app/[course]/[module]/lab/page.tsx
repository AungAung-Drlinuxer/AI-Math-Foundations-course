import Link from "next/link";
import { notFound } from "next/navigation";
import CodeListing from "@/components/CodeListing";
import LabRunner from "@/components/LabRunner";
import LabViewer from "@/components/LabViewer";
import DrillList from "@/components/DrillList";
import { getCourse, getModule } from "@/lib/content";

export default async function LabPage({
  params,
}: {
  params: Promise<{ course: string; module: string }>;
}) {
  const { course, module } = await params;
  const c = getCourse(course);
  const mod = getModule(course, module);
  if (!c || !mod) notFound();
  const interactive = !mod.forceReadonly &&
    (c.labKind === "pyodide" || (c.labKind === "mixed" && mod.labType === "python"));
  return (
    <>
      <div className="lab-intro">
        <h2>Lab — {mod.short}</h2>
        {interactive ? (
          <p>
            အောက်ပါ code ကို တိုက်ရိုက် ပြင်နိုင်သည်။ <strong>Run</strong> နှိပ်လျှင် သင်၏ browser ထဲတွင်
            Pyodide (Python in WebAssembly) ဖြင့် run ပြီး output ကို အောက်တွင် ပြမည်။ Exercise {mod.exerciseCount} ခုလုံး{" "}
            <code>[OK]</code> ထွက်လျှင် အလိုအလျောက် မှတ်ထားမည်။ Exercise ဖော်ပြချက်ကို{" "}
            <Link href={`/${course}/${mod.slug}/exercise/`}>လေ့ကျင့်ခန်း</Link> တွင်လည်းကောင်း၊ အဖြေကို{" "}
            <Link href={`/${course}/${mod.slug}/solution/`}>အဖြေ</Link> တွင်လည်းကောင်း ကြည့်နိုင်သည်။
          </p>
        ) : (
          <p>
            {mod.labType === "typescript"
              ? "TypeScript lab — Node v26 ၏ native type stripping ဖြင့် run နိုင်သည်။ ကုဒ်ကို ဖတ်ရှု၍ ကူးယူနိုင်သည်။"
              : "Python lab — standard library သာ သုံးထားသည်။ ကုဒ်ကို ဖတ်ရှု၍ ကူးယူနိုင်သည်။"}{" "}
            Terminal တွင် <code>{mod.labRun}</code> ဖြင့် run နိုင်သည်။ ဖတ်ပြီးကြောင်း အောက်တွင် မှတ်နိုင်သည်။
          </p>
        )}
      </div>
      {interactive ? (
        <LabRunner
          key={`${course}/${mod.slug}`}
          courseId={course}
          slug={mod.slug}
          initialCode={mod.lab}
          moduleTitle={mod.title}
          exerciseCount={mod.exerciseCount}
        />
      ) : (
        <LabViewer
          courseId={course}
          slug={mod.slug}
          code={mod.lab}
          moduleTitle={mod.short}
          labType={mod.labType}
          labFile={mod.labFile}
          labRun={mod.labRun}
          exerciseCount={mod.exerciseCount}
        />
      )}
      {mod.labs && mod.labs.length > 0 ? (
        <DrillList
          drills={mod.labs}
          moduleTitle={mod.short}
          title={`လေ့ကျင့်ခန်း + အဖြေ + quiz lab (${mod.labs.length} ခု — တစ်ခုချင်း run နိုင်)`}
          hint="Lab တစ်ခုစီတွင် ပိုင်း ၃ ပိုင်း ပါသည် — လေ့ကျင့်ခန်း ၃ ခု၊ အဖြေ ၃ ခု (အဆင့်လိုက် ရှင်းလင်းချက်) နှင့် quiz ၃ မေး (အဖြေ အလိုအလျောက် စစ်ဆေးသည်)။ Run နှိပ်လျှင် ထို lab တစ်ခုတည်း browser ထဲတွင် run မည် — Python မလိုပါ။"
        />
      ) : null}
      {mod.drills && mod.drills.length > 0 ? (
        <DrillList drills={mod.drills} moduleTitle={mod.short} />
      ) : null}
      {mod.codeFiles.length > 0 ? (
        <>
          <h2 className="section-h">Module code — code/</h2>
          <CodeListing files={mod.codeFiles} courseId={course} />
        </>
      ) : null}
    </>
  );
}
