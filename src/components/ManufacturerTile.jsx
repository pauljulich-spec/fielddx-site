import { useNavigate } from 'react-router-dom'

export default function ManufacturerTile({ manufacturer }) {
  const navigate = useNavigate()

  return (
    <button
      onClick={() => navigate(`/${manufacturer.slug}`)}
      className="bg-slate-800 border border-slate-700 rounded-xl p-4 text-left
                 hover:border-blue-500 hover:bg-slate-750 active:bg-slate-700
                 transition-colors min-h-[100px] flex flex-col justify-between"
    >
      <span className="text-base font-semibold text-white leading-tight">
        {manufacturer.name}
      </span>
      <span className="text-xs text-slate-400 mt-2">
        {manufacturer.total_codes} codes
      </span>
    </button>
  )
}
