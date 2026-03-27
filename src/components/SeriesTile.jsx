import { useNavigate } from 'react-router-dom'

const CODE_TYPE_LABELS = {
  LED_BLINK_COLOR: 'LED Blink Color',
  LED_BLINK_AMBER: 'LED Blink Amber',
  LED_BLINK_SIMPLE: 'LED Blink',
  DIGIT_2: '2-Digit Display',
  DIGIT_ALPHA: 'Alphanumeric Display',
  STATUS_LIGHT: 'Status Light',
  BOARD_JUMPER: 'Board Jumper',
}

export default function SeriesTile({ series, manufacturerSlug, equipmentType }) {
  const navigate = useNavigate()
  const codeCount = series.error_codes?.length || 0
  const models = series.applicable_models || []
  const displayModels = models.length > 5
    ? models.slice(0, 5).map(m => m.replace(/[A-Z]\d{2}[A-Z]\d{2}[A-Z]$/, '').replace(/B\d{2}MP\d{2}C$/, '')).join(' \u00b7 ') + ' \u2026'
    : models.map(m => {
        const short = m.match(/^[A-Z]+\d+[A-Z]?/)?.[0] || m
        return short
      }).join(' \u00b7 ')

  return (
    <button
      onClick={() => navigate(`/${manufacturerSlug}/${equipmentType}`, {
        state: { expandSeries: series.series_id }
      })}
      className="bg-slate-800 border border-slate-700 rounded-xl p-4 text-left w-full
                 hover:border-blue-500 active:bg-slate-700 transition-colors"
    >
      <div className="font-semibold text-white text-base leading-tight">
        {series.series_name}
      </div>
      {displayModels && (
        <div className="text-xs text-slate-500 mt-1.5 leading-relaxed font-mono">
          {displayModels}
        </div>
      )}
      <div className="flex items-center gap-3 mt-2.5">
        <span className="text-sm font-medium text-blue-400">
          {codeCount} fault code{codeCount !== 1 ? 's' : ''}
        </span>
        <span className="text-xs text-slate-500">
          {CODE_TYPE_LABELS[series.code_type] || series.code_type}
        </span>
      </div>

      {/* Inline code list */}
      <div className="mt-3 border-t border-slate-700 pt-3 flex flex-col gap-2">
        {(series.error_codes || []).map(code => (
          <CodeRow
            key={code.code_id}
            code={code}
            manufacturerSlug={manufacturerSlug}
            equipmentType={equipmentType}
            seriesId={series.series_id}
          />
        ))}
      </div>
    </button>
  )
}

function CodeRow({ code, manufacturerSlug, equipmentType, seriesId }) {
  const navigate = useNavigate()

  const severityColors = {
    HARD_LOCKOUT: 'bg-red-500',
    SOFT_LOCKOUT: 'bg-amber-500',
    ALERT_NO_LOCKOUT: 'bg-blue-500',
    CONTINUOUS_OPERATION: 'bg-green-500',
  }

  return (
    <div
      onClick={(e) => {
        e.stopPropagation()
        navigate(`/${manufacturerSlug}/${equipmentType}/${seriesId}/${code.code_id}`)
      }}
      className="flex items-start gap-2.5 py-1.5 px-2 -mx-2 rounded-lg
                 hover:bg-slate-700/50 active:bg-slate-700 cursor-pointer transition-colors"
    >
      <span className={`w-2 h-2 rounded-full mt-1.5 flex-shrink-0 ${severityColors[code.severity] || 'bg-slate-500'}`} />
      <div className="min-w-0">
        <span className="text-sm font-medium text-slate-200 block">{code.code_display}</span>
        <span className="text-xs text-slate-400 block truncate">{code.description}</span>
      </div>
    </div>
  )
}
