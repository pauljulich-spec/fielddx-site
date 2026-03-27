import { useParams, useNavigate } from 'react-router-dom'
import { useEquipmentData } from '../hooks/useFieldDXData'
import SeriesTile from '../components/SeriesTile'
import BackButton from '../components/BackButton'

export default function SeriesScreen() {
  const { manufacturerSlug, equipmentType } = useParams()
  const navigate = useNavigate()
  const { data, loading } = useEquipmentData(manufacturerSlug, equipmentType)

  if (loading) return null
  if (!data) return <div className="p-4 text-red-400">Equipment data not found.</div>

  const et = data.equipment_types?.[0]
  const series = et?.series || []
  const typeDisplay = et?.type_display || equipmentType.replace(/_/g, ' ')

  return (
    <div className="min-h-screen bg-slate-900 pb-8">
      <header className="bg-slate-800 border-b border-slate-700 px-4 py-4">
        <BackButton onClick={() => navigate(`/${manufacturerSlug}`)} />
        <h1 className="text-xl font-bold text-white mt-2">
          {data.manufacturer} — {typeDisplay}
        </h1>
        <p className="text-sm text-slate-400 mt-0.5">
          {series.length} series &middot; Select to view codes
        </p>
      </header>

      <main className="px-3 pt-4">
        <div className="flex flex-col gap-3">
          {series.map(s => (
            <SeriesTile
              key={s.series_id}
              series={s}
              manufacturerSlug={manufacturerSlug}
              equipmentType={equipmentType}
            />
          ))}
        </div>
        {series.length === 0 && (
          <p className="text-slate-500 text-center mt-8">No series data available.</p>
        )}
      </main>
    </div>
  )
}
