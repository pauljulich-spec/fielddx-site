const SEVERITY_STYLES = {
  HARD_LOCKOUT: {
    border: 'border-l-red-500',
    badge: 'bg-red-500/20 text-red-400',
    label: 'HARD LOCKOUT',
  },
  SOFT_LOCKOUT: {
    border: 'border-l-amber-500',
    badge: 'bg-amber-500/20 text-amber-400',
    label: 'SOFT LOCKOUT',
  },
  ALERT_NO_LOCKOUT: {
    border: 'border-l-blue-500',
    badge: 'bg-blue-500/20 text-blue-400',
    label: 'ALERT',
  },
  CONTINUOUS_OPERATION: {
    border: 'border-l-green-500',
    badge: 'bg-green-500/20 text-green-400',
    label: 'NORMAL OPERATION',
  },
}

export default function CodeCard({ code, series }) {
  const style = SEVERITY_STYLES[code.severity] || SEVERITY_STYLES.ALERT_NO_LOCKOUT
  const hasCauses = code.probable_causes?.length > 0
  const hasActions = code.corrective_actions?.length > 0
  const hasSafety = code.safety_flags?.length > 0

  return (
    <div className={`bg-slate-800 rounded-xl border border-slate-700 border-l-4 ${style.border} overflow-hidden`}>
      {/* Header */}
      <div className="px-4 py-4 border-b border-slate-700">
        <span className={`inline-block text-xs font-bold px-2 py-0.5 rounded ${style.badge} mb-2`}>
          {style.label}
        </span>
        <h2 className="text-lg font-bold text-white">{code.code_display}</h2>
        <p className="text-sm text-slate-300 mt-1 leading-relaxed">{code.description}</p>
      </div>

      {/* Safety Flags */}
      {hasSafety && (
        <div className="px-4 py-3 border-b border-slate-700 bg-red-500/5">
          <h3 className="text-xs font-bold text-red-400 uppercase tracking-wider mb-1.5">Safety</h3>
          {code.safety_flags.map((flag, i) => (
            <div key={i} className="text-sm text-red-300 flex items-start gap-2">
              <span className="text-red-500 mt-0.5">&#9888;</span>
              <span>{flag.replace(/_/g, ' ')}</span>
            </div>
          ))}
        </div>
      )}

      {/* Probable Causes */}
      {hasCauses && (
        <div className="px-4 py-3 border-b border-slate-700">
          <h3 className="text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">
            Probable Causes
          </h3>
          <ol className="space-y-1.5">
            {code.probable_causes.map((cause, i) => (
              <li key={i} className="text-sm text-slate-300 flex items-start gap-2.5">
                <span className="text-slate-500 font-mono text-xs mt-0.5 w-4 flex-shrink-0 text-right">
                  {i + 1}.
                </span>
                <span>{cause}</span>
              </li>
            ))}
          </ol>
        </div>
      )}

      {/* Corrective Actions */}
      {hasActions && (
        <div className="px-4 py-3 border-b border-slate-700">
          <h3 className="text-xs font-bold text-slate-400 uppercase tracking-wider mb-2">
            Corrective Actions
          </h3>
          <ol className="space-y-1.5">
            {code.corrective_actions.map((action, i) => (
              <li key={i} className="text-sm text-slate-300 flex items-start gap-2.5">
                <span className="text-slate-500 font-mono text-xs mt-0.5 w-4 flex-shrink-0 text-right">
                  {i + 1}.
                </span>
                <span>{action}</span>
              </li>
            ))}
          </ol>
        </div>
      )}

      {/* Reset Method */}
      {code.reset_method && (
        <div className="px-4 py-3 border-b border-slate-700">
          <h3 className="text-xs font-bold text-slate-400 uppercase tracking-wider mb-1">Reset</h3>
          <p className="text-sm text-slate-300">{code.reset_method}</p>
        </div>
      )}

      {/* Source Reference */}
      {code.source_doc && (
        <div className="px-4 py-3 bg-slate-800/50">
          <p className="text-xs text-slate-500">
            Source: {code.source_doc}
            {code.source_doc_number && ` \u2022 ${code.source_doc_number}`}
            {code.source_page && ` p${code.source_page}`}
          </p>
        </div>
      )}
    </div>
  )
}
