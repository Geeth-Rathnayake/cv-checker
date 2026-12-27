import { Briefcase } from 'lucide-react';

export function LandingPage() {
  return (
    <main className="flex min-h-screen items-center justify-center bg-slate-50 p-6 text-slate-900">
      <section className="max-w-lg rounded-xl border border-slate-200 bg-white p-8 shadow-sm">
        <div className="mb-4 flex items-center gap-3">
          <Briefcase className="h-7 w-7 text-slate-700" aria-hidden="true" />
          <h1 className="text-xl font-semibold">Applicant Portal — Phase 01 Foundation</h1>
        </div>
        <p className="text-sm text-slate-600">
          Independent Applicant frontend placeholder running on Vite + React + TypeScript + Tailwind
          CSS. Candidate registration and job application workflows will be implemented in later
          phases.
        </p>
      </section>
    </main>
  );
}
