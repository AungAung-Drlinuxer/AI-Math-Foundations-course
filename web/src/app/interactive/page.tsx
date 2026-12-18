import type { Metadata } from "next";
import MathInteractive from "@/components/MathInteractive";

export const metadata: Metadata = {
  title: "Interactive သင်္ချာ — slider ဖြင့် စမ်းကြည့်ခြင်း",
  description:
    "Vector, matrix transformation, derivative, gradient descent, Bayes, softmax, PCA, floating point, Fourier — browser ထဲတွင် တိုက်ရိုက် စမ်းနိုင်သည့် demo များ။",
};

export default function InteractivePage() {
  return <MathInteractive />;
}
