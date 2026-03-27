import { useNavigate } from 'react-router-dom'

export default function EquipmentTypeTile({ equipmentType, icon, manufacturerSlug }) {
  const navigate = useNavigate()
  const seriesCount = equipmentType.series_count || 0

  return (
    <button
      onClick={() => navigate(`/${manufacturerSlug}/${equipmentType.type}`)}
      className="bg-slate-800 border border-slate-700 rounded-xl p-4 text-left
                 hover:border-blue-500 active:bg-slate-700
                 transition-colors min-h-[100px] flex flex-col justify-between"
    >
      <span className="text-2xl">{icon}</span>
      <div className="mt-2">
        <span className="text-base font-semibold text-white leading-tight block">
          {equipmentType.type_display}
        </span>
        <span className="text-xs text-slate-400 mt-1 block">
          {seriesCount} series
        </span>
      </div>
    </button>
  )
}
